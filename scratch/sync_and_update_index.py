import re

with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Helper function to replace inline templates
def replace_inline_template(html, tpl_id, file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        new_content = f.read()
    start_tag = f'<script type="text/ng-template" id="{tpl_id}">'
    s = html.find(start_tag)
    if s == -1:
        print(f"Warning: {start_tag} not found!")
        return html
    e = html.find('</script>', s)
    if e == -1:
        print(f"Warning: </script> for {tpl_id} not found!")
        return html
    return html[:s] + start_tag + '\n' + new_content + '\n  ' + html[e:]

# 1. Sync views
index_html = replace_inline_template(index_html, 'views/home.html', 'views/home.html')
index_html = replace_inline_template(index_html, 'views/travel.html', 'views/travel.html')
index_html = replace_inline_template(index_html, 'views/gift-cards.html', 'views/gift-cards.html')
index_html = replace_inline_template(index_html, 'views/gift-card-detail.html', 'views/gift-card-detail.html')

# 2. Update Shared Modal Markup in index.html
old_modal_pattern = r'<div class="shared-modal-backdrop"[\s\S]*?<!-- Modal Body \(Pre-success\) -->'

new_modal_header_and_summary = '''<div
    class="shared-modal-backdrop"
    ng-if="isModalOpen"
    ng-click="handleBackdropClick($event)"
    role="dialog"
    aria-modal="true"
    aria-labelledby="modal-title"
  >
    <div class="shared-modal-dialog" ng-click="$event.stopPropagation()">
      <!-- Modal Header (16px semibold + 32px close button) -->
      <div class="shared-modal-header">
        <h2 id="modal-title" class="shared-modal-title">
          {{modalVariant === 'travel' ? 'Enquire about this package' : 'Enquire about this gift card'}}
        </h2>
        <button
          type="button"
          class="shared-modal-close-btn"
          ng-click="closeModal()"
          aria-label="Close dialog"
        >&times;</button>
      </div>

      <!-- 56px High Summary Strip (44px Thumbnail + Name + Subtitle) -->
      <div class="modal-summary-strip" ng-if="modalVariant === 'travel' && modalData.title">
        <div class="modal-summary-thumb-box">
          <img ng-if="modalData.image" ng-src="{{modalData.image}}" alt="{{modalData.alt}}" style="width: 100%; height: 100%; object-fit: cover; border-radius: 10px;" />
          <div ng-if="!modalData.image" style="width: 100%; height: 100%; background: #EDEBF2; color: var(--text-muted); border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 600;">Bali</div>
        </div>
        <div class="modal-summary-text">
          <h3 class="modal-summary-name">{{modalData.title}}</h3>
          <p class="modal-summary-sub">
            <span ng-if="modalData.destination">{{modalData.destination}}</span>
            <span ng-if="modalData.destination && modalData.duration"> &bull; </span>
            <span ng-if="modalData.duration">{{modalData.duration}}</span>
          </p>
        </div>
      </div>

      <div class="modal-summary-strip" ng-if="modalVariant === 'gift_card' && modalData.name">
        <div class="modal-summary-thumb-box">
          <img
            ng-if="modalData.image"
            ng-src="{{modalData.image}}"
            alt="{{modalData.name}}"
            style="width: 100%; height: 100%; object-fit: cover; border-radius: 10px;"
          />
          <div ng-if="!modalData.image" style="width: 100%; height: 100%; background: #EDEBF2; color: var(--text-muted); border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 11px; font-weight: 600;">
            {{modalData.name.slice(0, 2)}}
          </div>
        </div>
        <div class="modal-summary-text">
          <h3 class="modal-summary-name">{{modalData.name}} Gift Card</h3>
          <p class="modal-summary-sub">Value: &#8377;{{modalData.amount | number:0}}</p>
        </div>
      </div>

      <!-- Modal Body (Pre-success) -->'''

index_html = re.sub(old_modal_pattern, new_modal_header_and_summary, index_html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)

print("Synchronized all templates and updated modal in index.html.")

