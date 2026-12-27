---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 1
  name: labelixa-com Agentic Access
  operation_count: 124
  slug: labelixa-com-agentic-access
  summary_line: 124 operations · 89 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Accounts API from labelixa-com — 1 operation(s) for accounts.
  name: labelixa-com Accounts API
  phrasing_intents:
  - id: signup_v1_accounts_post
    intent: Create a Free account and get an API key
    question: How do I sign up for a Free account and get an API key?
  phrasing_ops: 1
  slug: labelixa-com-accounts-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Agents API from labelixa-com — 12 operation(s) for agents.
  name: labelixa-com Agents API
  phrasing_intents:
  - id: agent_kodu_v1_agents_pairing_codes_post
    intent: Create a DirectPrint agent pairing code
    question: How do I get a one-time code to pair a DirectPrint agent?
  - id: agent_eslestir_v1_agents_pair_post
    intent: Pair a DirectPrint agent with a code
    question: How does an agent exchange a pairing code for its credentials?
  - id: agent_listesi_v1_agents_get
    intent: List DirectPrint agents and last seen
    question: Which DirectPrint agents are in my workspace and when did each last connect?
  - id: agent_kaldir_v1_agents__agent_id__delete
    intent: Remove a DirectPrint agent
    question: How do I remove an agent from my workspace?
  - id: agent_yoklama_v1_agents_heartbeat_post
    intent: Report an agent's liveness
    question: How does a DirectPrint agent report it is still connected?
  - id: agent_baglanti_baslat_v1_agents_connect_start_post
    intent: Start a code-free agent connection
    question: How does an agent start a code-free setup connection request?
  - id: agent_baglanti_yokla_v1_agents_connect_poll_post
    intent: Poll a code-free agent connection
    question: How does an agent poll whether the user approved its connection?
  - id: agent_cihaz_kaydet_v1_agents_devices_register_post
    intent: Register a printer found by an agent
    question: How does a DirectPrint agent register a printer it discovered?
  phrasing_ops: 12
  slug: labelixa-com-agents-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Audit API from labelixa-com — 1 operation(s) for audit.
  name: labelixa-com Audit API
  phrasing_intents:
  - id: denetim_izi_ucu_v1_audit_get
    intent: Read the workspace audit trail
    question: Who changed what in my workspace and when?
  phrasing_ops: 1
  slug: labelixa-com-audit-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Barcode Check API from labelixa-com — 1 operation(s) for barcode check.
  name: labelixa-com Barcode Check API
  phrasing_intents:
  - id: barkod_kontrol_ucu_v1_barcode_check_post
    intent: Check whether a label's barcode can be read
    question: Can I test a label's barcode at a specific resolution before printing it?
  phrasing_ops: 1
  slug: labelixa-com-barcode-check-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Barcodes API from labelixa-com — 2 operation(s) for barcodes.
  name: labelixa-com Barcodes API
  phrasing_intents:
  - id: barcode_catalog_v1_barcodes_catalog_get
    intent: List supported barcode types
    question: Which barcode types does Labelixa support?
  - id: barcode_v1_barcodes_get
    intent: Generate a barcode image
    question: How do I generate a QR code or barcode from text?
  phrasing_ops: 2
  slug: labelixa-com-barcodes-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Bc API from labelixa-com — 4 operation(s) for bc.
  name: labelixa-com Bc API
  phrasing_intents:
  - id: bc_kiraci_listesi_v1_bc_tenants_get
    intent: List Business Central tenant mappings
    question: Which Business Central tenants and companies are mapped to my account?
  - id: bc_kiraci_ekle_v1_bc_tenants_post
    intent: Map a Business Central tenant
    question: How do I connect a Business Central tenant and company to my account?
  - id: bc_kiraci_sil_v1_bc_tenants__eslesme_id__delete
    intent: Delete a Business Central tenant mapping
    question: How do I remove a Business Central tenant mapping?
  - id: bc_baski_gonder_v1_bc_print_post
    intent: Print from Business Central
    question: How do I print labels from Business Central through Labelixa?
  - id: bc_sozluk_getir_v1_bc_dictionary_get
    intent: Get the Business Central field dictionary
    question: Which Business Central fields map to label variables?
  phrasing_ops: 5
  slug: labelixa-com-bc-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Billing API from labelixa-com — 1 operation(s) for billing.
  name: labelixa-com Billing API
  phrasing_intents:
  - id: billing_portal_v1_billing_portal_get
    intent: Get the customer billing portal link
    question: How does a customer update their card or cancel their subscription?
  phrasing_ops: 1
  slug: labelixa-com-billing-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Bulk API from labelixa-com — 4 operation(s) for bulk.
  name: labelixa-com Bulk API
  phrasing_intents:
  - id: bulk_is_olustur_v1_bulk_jobs_post
    intent: Start a bulk label generation job
    question: How do I generate many labels in one bulk job?
  - id: bulk_is_gecmisi_v1_bulk_jobs_get
    intent: List my bulk jobs
    question: What bulk jobs have I run recently?
  - id: bulk_is_iptal_v1_bulk_jobs__is_id__cancel_post
    intent: Cancel a pending bulk job
    question: Can I cancel a bulk job that hasn't started yet?
  - id: bulk_is_indir_v1_bulk_jobs__is_id__download_get
    intent: Download a finished bulk job's output
    question: Where do I get the labels a finished bulk job produced?
  - id: bulk_is_durumu_v1_bulk_jobs__is_id__get
    intent: Check a bulk job's status
    question: Has my bulk job finished yet?
  phrasing_ops: 5
  slug: labelixa-com-bulk-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Capabilities API from labelixa-com — 1 operation(s) for capabilities.
  name: labelixa-com Capabilities API
  phrasing_intents:
  - id: yetenekler_v1_capabilities_get
    intent: Check which features I can use
    question: Which flag-gated features are available to me right now?
  phrasing_ops: 1
  slug: labelixa-com-capabilities-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Checkout API from labelixa-com — 1 operation(s) for checkout.
  name: labelixa-com Checkout API
  phrasing_intents:
  - id: checkout_v1_checkout_post
    intent: Start a checkout session
    question: How do I open a Stripe checkout session for a plan?
  phrasing_ops: 1
  slug: labelixa-com-checkout-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Commands API from labelixa-com — 1 operation(s) for commands.
  name: labelixa-com Commands API
  phrasing_intents:
  - id: command_reference_v1_commands_get
    intent: Get the ZPL command dictionary
    question: What ZPL command codes and format strings are available?
  phrasing_ops: 1
  slug: labelixa-com-commands-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Compatibility API from labelixa-com — 1 operation(s) for compatibility.
  name: labelixa-com Compatibility API
  phrasing_intents:
  - id: uyumluluk_denetle_v1_compatibility_post
    intent: Check ZPL compatibility risk for a printer
    question: Is a given Zebra printer model compatible with ZPL?
  phrasing_ops: 1
  slug: labelixa-com-compatibility-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Connectors API from labelixa-com — 3 operation(s) for connectors.
  name: labelixa-com Connectors API
  phrasing_intents:
  - id: konnektor_ayar_listesi_v1_connectors_get
    intent: List stored connector settings
    question: Which connector configurations are saved?
  - id: konnektor_ayar_ekle_v1_connectors_post
    intent: Save a connector configuration
    question: How do I store a connector configuration?
  - id: konnektor_ayar_sil_v1_connectors__ayar_id__delete
    intent: Delete a connector configuration
    question: How do I delete a saved connector configuration?
  - id: konnektor_calistir_v1_connectors__ayar_id__run_post
    intent: Run a connector capability
    question: How do I run a stored connector capability?
  phrasing_ops: 4
  slug: labelixa-com-connectors-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Convert API from labelixa-com — 3 operation(s) for convert.
  name: labelixa-com Convert API
  phrasing_intents:
  - id: sbpl_to_zpl_ucu_v1_convert_sbpl_to_zpl_post
    intent: Convert SATO SBPL code to ZPL
    question: How do I turn SATO SBPL label code into ZPL?
  - id: dpl_to_zpl_ucu_v1_convert_dpl_to_zpl_post
    intent: Convert Datamax DPL code to ZPL
    question: What's the way to convert Datamax DPL label code into ZPL?
  - id: ipl_to_zpl_ucu_v1_convert_ipl_to_zpl_post
    intent: Convert Intermec IPL code to ZPL
    question: How do I convert Intermec IPL label code to ZPL?
  phrasing_ops: 3
  slug: labelixa-com-convert-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Cpcl API from labelixa-com — 2 operation(s) for cpcl.
  name: labelixa-com Cpcl API
  phrasing_intents:
  - id: cpcl_render_v1_cpcl_render_post
    intent: Render CPCL to a PNG preview
    question: How do I turn CPCL code into a PNG preview at 203 dpi?
  - id: cpcl_diagnostics_v1_cpcl_diagnostics_post
    intent: Lint CPCL code for errors
    question: Can I validate CPCL code and get line numbers for errors?
  phrasing_ops: 2
  slug: labelixa-com-cpcl-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Designs API from labelixa-com — 1 operation(s) for designs.
  name: labelixa-com Designs API
  phrasing_intents:
  - id: tasarim_zpl_v1_designs_zpl_post
    intent: Convert a design to ZPL
    question: How do I turn a design JSON document into ZPL for a label printer?
  phrasing_ops: 1
  slug: labelixa-com-designs-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Devices API from labelixa-com — 4 operation(s) for devices.
  name: labelixa-com Devices API
  phrasing_intents:
  - id: cihaz_listesi_v1_devices_get
    intent: List registered printers
    question: Which printers are registered on my account?
  - id: cihaz_ekle_v1_devices_post
    intent: Register a printer profile
    question: How do I register a new printer so I can print to it?
  - id: cihaz_sil_v1_devices__cihaz_id__delete
    intent: Delete a printer profile
    question: Can I remove a printer I decommissioned?
  - id: cihaz_durumu_v1_devices__cihaz_id__status_get
    intent: Check a printer's status
    question: Is my printer online and accepting jobs?
  - id: cihaz_test_baskisi_v1_devices__cihaz_id__test_print_post
    intent: Queue a test label
    question: How do I verify a printer is set up correctly without sending ZPL?
  phrasing_ops: 5
  slug: labelixa-com-devices-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Diagnostics API from labelixa-com — 2 operation(s) for diagnostics.
  name: labelixa-com Diagnostics API
  phrasing_intents:
  - id: diagnostics_v1_diagnostics_post
    intent: Lint ZPL without rendering
    question: Can I check ZPL for errors without rendering it?
  - id: diagnostics_full_v1_diagnostics_full_post
    intent: Get a full ZPL health report
    question: Can I get a size, DPI and memory summary along with ZPL lint findings?
  phrasing_ops: 2
  slug: labelixa-com-diagnostics-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Dpi API from labelixa-com — 2 operation(s) for dpi.
  name: labelixa-com Dpi API
  phrasing_intents:
  - id: dpi_analyze_v1_dpi_analyze_post
    intent: Estimate a label's DPI and size
    question: How do I estimate the dots per inch of a ZPL label?
  - id: dpi_convert_v1_dpi_convert_post
    intent: Rescale ZPL between DPIs
    question: Can I rescale ZPL coordinates from one DPI to another?
  phrasing_ops: 2
  slug: labelixa-com-dpi-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Epl API from labelixa-com — 2 operation(s) for epl.
  name: labelixa-com Epl API
  phrasing_intents:
  - id: epl_render_v1_epl_render_post
    intent: Render EPL code to a PNG preview
    question: How do I turn EPL code into a 203 dpi PNG preview?
  - id: epl_diagnostics_v1_epl_diagnostics_post
    intent: Lint EPL code for errors
    question: Can I check my EPL code for errors before sending it to a printer?
  phrasing_ops: 2
  slug: labelixa-com-epl-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Fields API from labelixa-com — 2 operation(s) for fields.
  name: labelixa-com Fields API
  phrasing_intents:
  - id: alan_tablosu_ucu_v1_fields_post
    intent: Get field positions and sizes on a label
    question: Where is every field positioned on my label, and how big is it?
  - id: alan_haritasi_ucu_v1_fields_map_post
    intent: Get editable field offsets in a ZPL label
    question: How do I find the text and barcode field positions in a ZPL so I can edit one?
  phrasing_ops: 2
  slug: labelixa-com-fields-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Folders API from labelixa-com — 2 operation(s) for folders.
  name: labelixa-com Folders API
  phrasing_intents:
  - id: klasor_listesi_v1_folders_get
    intent: List folders with label counts
    question: How many labels are in each of my folders?
  - id: klasor_olustur_v1_folders_post
    intent: Create a folder
    question: How do I create a new folder to organize labels?
  - id: klasor_adlandir_v1_folders__klasor_id__patch
    intent: Rename a folder
    question: How do I rename an existing folder?
  - id: klasor_sil_v1_folders__klasor_id__delete
    intent: Delete a folder
    question: What happens to the labels inside a folder when I delete it?
  phrasing_ops: 4
  slug: labelixa-com-folders-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Fonts API from labelixa-com — 6 operation(s) for fonts.
  name: labelixa-com Fonts API
  phrasing_intents:
  - id: font_to_zpl_v1_fonts_post
    intent: Convert a font file to a ZPL font download command
    question: How do I turn a TrueType font into a ZPL ~DU command?
  - id: font_bellek_yukle_v1_fonts_library_post
    intent: Upload a font into account font memory
    question: How do I add a custom font so it's available on every label?
  - id: font_bellek_listesi_v1_fonts_library_get
    intent: List fonts stored in account font memory
    question: Which fonts have I uploaded into my account's font memory?
  - id: font_bellek_sil_v1_fonts_library__ad__delete
    intent: Delete a font from account font memory
    question: How do I remove a font I no longer need from my account?
  - id: font_embed_v1_fonts_embed_post
    intent: Embed a font into a ZPL label
    question: How do I make a ZPL label use a custom font instead of the printer's ROM font?
  - id: font_kalibrasyon_v1_fonts_kalibrasyon_get
    intent: Score fonts against Zebra font 0 metrics
    question: How close do my installed fonts come to matching Zebra font 0?
  - id: fonts_inspect_v1_fonts_inspect_post
    intent: Inspect fonts used in a ZPL label
    question: Which fonts and sizes does a ZPL label use?
  phrasing_ops: 7
  slug: labelixa-com-fonts-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Geri Bildirim API from labelixa-com — 1 operation(s) for geri bildirim.
  name: labelixa-com Geri Bildirim API
  phrasing_intents:
  - id: geri_bildirim_gonder_v1_geri_bildirim_post
    intent: Send user feedback
    question: How do I send feedback from my app?
  phrasing_ops: 1
  slug: labelixa-com-geri-bildirim-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Graphics API from labelixa-com — 2 operation(s) for graphics.
  name: labelixa-com Graphics API
  phrasing_intents:
  - id: image_to_graphic_v1_graphics_post
    intent: Convert an image to a ZPL graphic
    question: How do I turn a PNG into a ZPL graphic for my label printer?
  - id: graphic_preview_v1_graphics_preview_png_post
    intent: Preview a ZPL graphic as PNG
    question: How can I see what a ZPL graphic will look like before printing it?
  phrasing_ops: 2
  slug: labelixa-com-graphics-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Health API from labelixa-com — 1 operation(s) for health.
  name: labelixa-com Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check service health
    question: Is the Labelixa service up and responding?
  phrasing_ops: 1
  slug: labelixa-com-health-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Keys API from labelixa-com — 2 operation(s) for keys.
  name: labelixa-com Keys API
  phrasing_intents:
  - id: anahtar_listesi_v1_keys_get
    intent: List additional API keys
    question: Which additional API keys does my account have?
  - id: anahtar_olustur_v1_keys_post
    intent: Create an additional API key
    question: How do I get a new API key for my account?
  - id: anahtar_iptal_v1_keys__kimlik__delete
    intent: Revoke an additional API key
    question: Can I revoke an additional API key I no longer use?
  phrasing_ops: 3
  slug: labelixa-com-keys-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Labels API from labelixa-com — 17 operation(s) for labels.
  name: labelixa-com Labels API
  phrasing_intents:
  - id: etiket_olustur_v1_labels_post
    intent: Save a label template
    question: How do I save a new label template with its ZPL and canvas?
  - id: etiket_listesi_v1_labels_get
    intent: List label templates
    question: Which label templates do I have in Labelixa?
  - id: etiket_getir_v1_labels__etiket_id__get
    intent: Get a label template
    question: What ZPL and canvas does a specific label template contain?
  - id: etiket_guncelle_v1_labels__etiket_id__patch
    intent: Update a label template
    question: How do I change the ZPL of an existing label template?
  - id: etiket_sil_v1_labels__etiket_id__delete
    intent: Delete a label template
    question: How do I move a label template to the trash?
  - id: etiket_surumleri_v1_labels__etiket_id__versions_get
    intent: List a label template's versions
    question: What versions of a label template have been saved?
  - id: etiket_surum_getir_v1_labels__etiket_id__versions__surum__get
    intent: Get a label template version
    question: Can I fetch the ZPL and canvas of an older version of a label template?
  - id: etiket_surume_don_v1_labels__etiket_id__versions__surum__restore_post
    intent: Restore a label template to an older version
    question: How do I roll back a label template to an earlier version?
  phrasing_ops: 22
  slug: labelixa-com-labels-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Language Detect API from labelixa-com — 1 operation(s) for language detect.
  name: labelixa-com Language Detect API
  phrasing_intents:
  - id: language_detect_v1_language_detect_post
    intent: Detect the printer language of label code
    question: How do I tell whether raw label code is ZPL, EPL, TSPL or CPCL?
  phrasing_ops: 1
  slug: labelixa-com-language-detect-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Orientation API from labelixa-com — 1 operation(s) for orientation.
  name: labelixa-com Orientation API
  phrasing_intents:
  - id: orientation_analyze_v1_orientation_analyze_post
    intent: Check ZPL label orientation
    question: How do I check whether a ZPL label is oriented correctly?
  phrasing_ops: 1
  slug: labelixa-com-orientation-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Plans API from labelixa-com — 1 operation(s) for plans.
  name: labelixa-com Plans API
  phrasing_intents:
  - id: list_plans_v1_plans_get
    intent: List the plan tiers and their limits
    question: What rate limits and daily operation caps do the plans have?
  phrasing_ops: 1
  slug: labelixa-com-plans-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Print API from labelixa-com — 3 operation(s) for print.
  name: labelixa-com Print API
  phrasing_intents:
  - id: baski_gonder_v1_print_post
    intent: Queue a label print job
    question: How do I send a ZPL or EPL label to a printer?
  - id: baski_durumu_v1_print_jobs__job_id__get
    intent: Check a print job's status
    question: Has my queued label print job been dispatched yet?
  - id: baski_iptal_v1_print_jobs__job_id__cancel_post
    intent: Cancel a queued print job
    question: Can I cancel a print job that hasn't been dispatched yet?
  phrasing_ops: 3
  slug: labelixa-com-print-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Printers API from labelixa-com — 2 operation(s) for printers.
  name: labelixa-com Printers API
  phrasing_intents:
  - id: render_label_v1_printers__dpmm_dpmm_labels__width_x_height___index__post
    intent: Render one label at a given index
    question: How do I render a single label from a ZPL file at a specific index?
  - id: render_all_v1_printers__dpmm_dpmm_labels__width_x_height___post
    intent: Render all labels of a ZPL as a PDF
    question: How do I print every label in a ZPL file as one PDF?
  phrasing_ops: 2
  slug: labelixa-com-printers-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Printops API from labelixa-com — 3 operation(s) for printops.
  name: labelixa-com Printops API
  phrasing_intents:
  - id: printops_pano_v1_printops_dashboard_get
    intent: Get print job metrics
    question: How many labels have been delivered and what is the success rate?
  - id: printops_uyarilar_v1_printops_alerts_get
    intent: List print alerts
    question: Is any printer reporting a blocking status?
  - id: printops_denetim_v1_printops_audit_get
    intent: Audit print jobs
    question: What content and template did a specific printer print?
  phrasing_ops: 3
  slug: labelixa-com-printops-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Proof API from labelixa-com — 1 operation(s) for proof.
  name: labelixa-com Proof API
  phrasing_intents:
  - id: onay_raporu_ucu_v1_proof_post
    intent: Generate a shareable proof PDF for a label
    question: How do I turn a label review into a PDF with field values and diagnostics?
  phrasing_ops: 1
  slug: labelixa-com-proof-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Shipping Label API from labelixa-com — 1 operation(s) for shipping label.
  name: labelixa-com Shipping Label API
  phrasing_intents:
  - id: shipping_label_analyze_v1_shipping_label_analyze_post
    intent: Analyze a 4x6 shipping label
    question: Does this 4x6 shipping label meet the print quality rules?
  phrasing_ops: 1
  slug: labelixa-com-shipping-label-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Templates API from labelixa-com — 1 operation(s) for templates.
  name: labelixa-com Templates API
  phrasing_intents:
  - id: sablon_onizle_v1_templates__sablon_id__preview_png_get
    intent: Get a cached PNG preview of a template
    question: Can I get a static image preview of a template?
  phrasing_ops: 1
  slug: labelixa-com-templates-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Text API from labelixa-com — 1 operation(s) for text.
  name: labelixa-com Text API
  phrasing_intents:
  - id: metin_olc_v1_text_measure_post
    intent: Measure text width for label printing
    question: How many dots wide is a piece of text when printed on a label?
  phrasing_ops: 1
  slug: labelixa-com-text-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Tspl API from labelixa-com — 2 operation(s) for tspl.
  name: labelixa-com Tspl API
  phrasing_intents:
  - id: tspl_render_v1_tspl_render_post
    intent: Render TSPL to a PNG preview
    question: How do I turn my TSPL label code into a 203 dpi PNG preview?
  - id: tspl_diagnostics_v1_tspl_diagnostics_post
    intent: Lint TSPL code for errors
    question: How do I check my TSPL code for syntax errors with line numbers?
  phrasing_ops: 2
  slug: labelixa-com-tspl-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Usage API from labelixa-com — 1 operation(s) for usage.
  name: labelixa-com Usage API
  phrasing_intents:
  - id: usage_v1_usage_get
    intent: Check API key usage and quota
    question: How much of my API key's quota have I used in the last 7 days?
  phrasing_ops: 1
  slug: labelixa-com-usage-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Variables API from labelixa-com — 4 operation(s) for variables.
  name: labelixa-com Variables API
  phrasing_intents:
  - id: degisken_semasi_v1_variables_schema_post
    intent: Extract variables from a ZPL template
    question: What variables are in my ZPL label template?
  - id: degisken_bagla_v1_variables_bind_post
    intent: Bind one row of data to a template
    question: How do I print one label by filling its variables with data?
  - id: degisken_satirlari_bagla_v1_variables_bind_rows_post
    intent: Bind many rows to a template in one request
    question: Can I print a batch of labels from a template and a list of rows in one request?
  - id: degisken_csv_v1_variables_csv_post
    intent: Parse a CSV or XLSX file
    question: Can I preview the headers and first rows of a CSV or XLSX file before binding it?
  phrasing_ops: 4
  slug: labelixa-com-variables-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Verify API from labelixa-com — 1 operation(s) for verify.
  name: labelixa-com Verify API
  phrasing_intents:
  - id: barkod_dogrula_v1_verify_post
    intent: Read barcodes from a photo
    question: Can I read the barcodes on a photo of a printed label?
  phrasing_ops: 1
  slug: labelixa-com-verify-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Webhooks API from labelixa-com — 4 operation(s) for webhooks.
  name: labelixa-com Webhooks API
  phrasing_intents:
  - id: webhook_listesi_v1_webhooks_get
    intent: List webhook endpoints
    question: Which webhook endpoints are registered for my account?
  - id: webhook_ekle_v1_webhooks_post
    intent: Register a webhook endpoint
    question: How do I register a new outgoing webhook endpoint?
  - id: webhook_sir_yenile_v1_webhooks__uc_id__rotate_post
    intent: Rotate a webhook's signing secret
    question: How do I rotate a webhook's signing secret without downtime?
  - id: webhook_sil_v1_webhooks__uc_id__delete
    intent: Delete a webhook endpoint
    question: How do I remove a webhook endpoint I no longer use?
  - id: stripe_webhook_v1_webhooks_stripe_post
    intent: Receive Stripe subscription events
    question: How do I receive Stripe subscription events through a webhook?
  phrasing_ops: 5
  slug: labelixa-com-webhooks-api
- baseURL: https://api.labelixa.com
  baseurl_source: declared
  description: The Add Ons API from labelixa-com — 1 operation(s) for add ons.
  name: labelixa-com Add Ons API
  phrasing_intents:
  - id: ek_paket_al_v1_addons_post
    intent: Buy a usage add-on (removed)
    question: Can I still buy a usage add-on?
  phrasing_ops: 1
  slug: labelixa-com-add-ons-api
artifact_total: 83
common:
- group: other
  href: https://artifacts.apis.io/labelixa-com/capabilities/labelixa-com-capability-edges.yml
  title: labelixa-com Business Capability Map
  type: CapabilityMap
  url: capabilities/labelixa-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/labelixa-com/agentic-access/labelixa-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/labelixa-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/labelixa-com/rate-limits/labelixa-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/labelixa-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/labelixa-com/plans/labelixa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/labelixa-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/labelixa-com/rules/labelixa-com-rules.yml
  title: ''
  type: Spectral
  url: rules/labelixa-com-rules.yml
- group: design
  href: https://artifacts.apis.io/labelixa-com/json-ld/labelixa-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/labelixa-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/labelixa-com/vocabulary/labelixa-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/labelixa-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/labelixa-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/labelixa-com/data-model/labelixa-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/labelixa-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/labelixa-com/cli/labelixa-com-cli.yml
  title: ''
  type: CLI
  url: cli/labelixa-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/labelixa-com/changelog/labelixa-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/labelixa-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://labelixa.com/security
- group: auth
  href: https://artifacts.apis.io/labelixa-com/authentication/labelixa-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/labelixa-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/labelixa-com/lifecycle/labelixa-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/labelixa-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/labelixa-com/errors/labelixa-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/labelixa-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/labelixa-com/conformance/labelixa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/labelixa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/labelixa-com/llms/labelixa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labelixa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/labelixa-com/mcp/labelixa-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/labelixa-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/labelixa-com/well-known/labelixa-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/labelixa-com-security.txt
- group: auth
  href: https://artifacts.apis.io/labelixa-com/well-known/labelixa-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/labelixa-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/labelixa-com/well-known/labelixa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/labelixa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/labelixa-com/hosts/labelixa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labelixa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/labelixa-com/vendors/labelixa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/labelixa-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/labelixa-com/packages/labelixa-com-packages.yml
  title: ''
  type: SDKs
  url: packages/labelixa-com-packages.yml
- group: build
  href: https://artifacts.apis.io/labelixa-com/packages/labelixa-com-packages.yml
  title: ''
  type: Packages
  url: packages/labelixa-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://labelixa.com/status
- group: auth
  title: ''
  type: Security
  url: https://labelixa.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://labelixa.com/changelog
- group: auth
  href: https://artifacts.apis.io/labelixa-com/security/labelixa-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/labelixa-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/labelixa-com/security/labelixa-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/labelixa-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/labelixa-com/security/labelixa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labelixa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://labelixa.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://labelixa.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://labelixa.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://labelixa.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://labelixa.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://labelixa.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://labelixa.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://labelixa.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Labelixa
- group: commercial
  href: https://artifacts.apis.io/labelixa-com/terms/labelixa-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/labelixa-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/labelixa-com/privacy/labelixa-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/labelixa-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/labelixa-com/eligibility/labelixa-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/labelixa-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/labelixa-com/ai-preferences/labelixa-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/labelixa-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/labelixa-com/data-license/labelixa-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/labelixa-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/labelixa/agent-skills
created: '2026-10-30'
description: Labelixa provides a thermal label rendering and validation service that lets developers preview ZPL labels, generate barcodes, and integrate label rendering into applications via a REST API. The platform supports multiple printer languages (ZPL, EPL, TSPL, CPCL), offers a free tier with 5,000 labels and 10,000 requests per month, and emphasizes stateless processing to protect data privacy.
finops:
- has_sources: true
  method: derived
  name: labelixa-com Finops
  primary_unit: subscription
  service_category: ''
  slug: labelixa-com-finops
  template: false
image: https://labelixa.com/static/labelixa-logo.png
json_schemas:
- name: AddonRequest
  property_count: 1
  slug: labelixa-com-addon-request
- name: BaglamaIstegi
  property_count: 2
  slug: labelixa-com-baglama-istegi
- name: BaglantiBaslatIstegi
  property_count: 2
  slug: labelixa-com-baglanti-baslat-istegi
- name: BaglantiYoklaIstegi
  property_count: 1
  slug: labelixa-com-baglanti-yokla-istegi
- name: BaskiIstegi
  property_count: 12
  slug: labelixa-com-baski-istegi
- name: BcBaskiIstegi
  property_count: 19
  slug: labelixa-com-bc-baski-istegi
- name: Body_barkod_dogrula_v1_verify_post
  property_count: 1
  slug: labelixa-com-body-barkod-dogrula-v1-verify-post
- name: Body_degisken_csv_v1_variables_csv_post
  property_count: 1
  slug: labelixa-com-body-degisken-csv-v1-variables-csv-post
- name: Body_font_bellek_yukle_v1_fonts_library_post
  property_count: 1
  slug: labelixa-com-body-font-bellek-yukle-v1-fonts-library-post
- name: Body_font_embed_v1_fonts_embed_post
  property_count: 2
  slug: labelixa-com-body-font-embed-v1-fonts-embed-post
- name: Body_font_to_zpl_v1_fonts_post
  property_count: 1
  slug: labelixa-com-body-font-to-zpl-v1-fonts-post
- name: Body_image_to_graphic_v1_graphics_post
  property_count: 1
  slug: labelixa-com-body-image-to-graphic-v1-graphics-post
- name: BulkIsIstegi
  property_count: 7
  slug: labelixa-com-bulk-is-istegi
- name: CheckoutRequest
  property_count: 6
  slug: labelixa-com-checkout-request
- name: CihazIstegi
  property_count: 7
  slug: labelixa-com-cihaz-istegi
- name: EslestirmeIstegi
  property_count: 2
  slug: labelixa-com-eslestirme-istegi
- name: EslestirmeKoduIstegi
  property_count: 1
  slug: labelixa-com-eslestirme-kodu-istegi
- name: EtiketGuncelleme
  property_count: 8
  slug: labelixa-com-etiket-guncelleme
- name: EtiketIstegi
  property_count: 8
  slug: labelixa-com-etiket-istegi
- name: GeriBildirimIstegi
  property_count: 4
  slug: labelixa-com-geri-bildirim-istegi
- name: KlasorIstegi
  property_count: 1
  slug: labelixa-com-klasor-istegi
- name: KonnektorAyarIstegi
  property_count: 3
  slug: labelixa-com-konnektor-ayar-istegi
- name: KonnektorCalistirIstegi
  property_count: 2
  slug: labelixa-com-konnektor-calistir-istegi
- name: MetinOlcuIstegi
  property_count: 7
  slug: labelixa-com-metin-olcu-istegi
- name: SatirBaglamaIstegi
  property_count: 2
  slug: labelixa-com-satir-baglama-istegi
- name: SignupRequest
  property_count: 4
  slug: labelixa-com-signup-request
- name: WebhookIstegi
  property_count: 2
  slug: labelixa-com-webhook-istegi
jsonld:
- class_count: 32
  name: Labelixa Com Context
  property_count: 68
  slug: labelixa-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at labelixa.com.
  name: labelixa-com MCP Server
  slug: labelixa-com-mcp-yml
modified: '2026-10-30'
name: labelixa-com
nav: Providers
network: true
overview: 'labelixa-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Accounts API, Agents API, Audit API, and 41 more. Tagged areas include Company, Label Printing, Barcode Generation, ZPL API, and Developer Tools.


  The labelixa-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  labelixa-com''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 39 more developer resources.'
plans:
- name: labelixa-com Plans Pricing
  plan_count: 4
  slug: labelixa-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: labelixa-com Rate Limits
  slug: labelixa-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: labelixa-com API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: labelixa-com-rules
score:
  band: exemplar
  composite: 69.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.14
  coverage:
    artifact_dirs: 45
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 55.7
    developer_ergonomics: 71.4
    discoverability: 85.0
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 44
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/labelixa-com/labelixa-com-2026-11-03T134616.png
security:
- kind: authentication
  name: labelixa-com Authentication
  slug: labelixa-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: labelixa-com Domain Security
  slug: labelixa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: labelixa-com Vulnerability Disclosure
  slug: labelixa-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: labelixa-com Trust Center
  slug: labelixa-com-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: render-label
  slug: labelixa-com-render-label
  url: https://artifacts.apis.io/labelixa-com/skills/labelixa-com-render-label.md
slug: labelixa-com
tags:
- Company
- Label Printing
- Barcode Generation
- ZPL API
- Developer Tools
website: https://labelixa.com/
---
