---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/abmrespiratorycare/security/abmrespiratorycare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abmrespiratorycare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abmrc.com/
- group: company
  title: ''
  type: Blog
  url: https://abmrc.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://abmrc.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://abmrc.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://abmrc.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://abmrc.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/abmrc/
- group: agent
  href: https://artifacts.apis.io/abmrespiratorycare/llms/abmrespiratorycare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abmrespiratorycare-llms.txt
- group: commercial
  href: https://artifacts.apis.io/abmrespiratorycare/terms/abmrespiratorycare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abmrespiratorycare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abmrespiratorycare/privacy/abmrespiratorycare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abmrespiratorycare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abmrespiratorycare/eligibility/abmrespiratorycare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abmrespiratorycare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abmrespiratorycare/ai-preferences/abmrespiratorycare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abmrespiratorycare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abmrespiratorycare/data-license/abmrespiratorycare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abmrespiratorycare-data-license.yml
coverage:
  checked: '2026-09-06'
  detail: ABM Respiratory Care builds BiWaze airway-clearance and cough-assist hardware sold through demo requests and reimbursement channels, and its whole public presence is a WordPress marketing site at abmrc.com plus a WordPress eIFU manuals portal at eifu.abmrc.com — no api/developer/docs/ status subdomain resolves, and the only machine-readable endpoint on either host is the default WordPress core REST API at /wp-json/, which is CMS scaffolding rather than a product API.
  evidence:
  - status: 404
    url: https://abmrc.com/openapi.json
  - status: 404
    url: https://abmrc.com/llms.txt
  - status: 404
    url: https://abmrc.com/.well-known/agent-card.json
  - status: 404
    url: https://eifu.abmrc.com/openapi.json
  - status: 200
    url: https://abmrc.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-09-06'
description: 'ABM Respiratory Care (ABMRC, LLC — operating with Advanced Biomechanics Private Limited in Bangalore, India and Advanced Bio Machines PTE LTD in Singapore, with US headquarters in Eagan, Minnesota) is a privately held respiratory medical device manufacturer founded by CTO Vinay Joshi and led by CEO Greg Miller. It designs, manufactures and sells airway clearance and lung ventilation hardware under the BiWaze brand — BiWaze Clear (oscillation and lung expansion therapy) and BiWaze Cough (mechanical insufflation-exsufflation) — in both hospital and home-care configurations, sold through direct sales, demo requests and reimbursement channels rather than self-service signup. ABM Respiratory Care is a physical device company: it publishes no developer portal, no public API, no SDK and no machine-readable specification, and its entire public web surface is a WordPress marketing site at abmrc.com plus a separate WordPress electronic instructions-for-use portal at eifu.abmrc.com.'
image: https://abmrc.com/wp-content/uploads/2025/11/product-001.webp
layout: provider
modified: '2026-09-06'
name: ABM Respiratory Care
nav: Providers
network: true
overview: 'ABM Respiratory Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Technology, and Respiratory Care.


  ABM Respiratory Care''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abmrespiratorycare/abmrespiratorycare-2026-10-11T092433.png
security:
- kind: domain-security
  name: ABM Respiratory Care Domain Security
  slug: abmrespiratorycare-domain-security
  summary_line: TLSv1.3 · DMARC
slug: abmrespiratorycare
tags:
- Company
- Medical Devices
- Healthcare
- Medical Technology
- Respiratory Care
- Airway Clearance
- Mechanical Ventilation
- Pulmonology
- Home Care
- Hospital Equipment
website: https://abmrc.com/
---
