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
  href: https://artifacts.apis.io/spr-therapeutics/security/spr-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spr-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sprpainrelief.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sprpainrelief.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.sprpainrelief.com/news-press-releases
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sprpainrelief.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sprpainrelief.com/terms-use
- group: agent
  href: https://artifacts.apis.io/spr-therapeutics/llms/spr-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spr-therapeutics-llms.txt
- group: commercial
  href: https://artifacts.apis.io/spr-therapeutics/terms/spr-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spr-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spr-therapeutics/privacy/spr-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spr-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spr-therapeutics/eligibility/spr-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spr-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spr-therapeutics/data-license/spr-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spr-therapeutics-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: SPR Therapeutics manufactures the SPRINT percutaneous nerve-stimulation device; its entire web estate is a Drupal marketing and clinical-evidence site, and the only software it ships is a consumer patient app and the credentialed SPRcare reimbursement portal, so there is no API, developer portal or machine-readable contract to profile.
  evidence:
  - status: 404
    url: https://www.sprpainrelief.com/openapi.json
  - status: 404
    url: https://www.sprpainrelief.com/.well-known/agent-card.json
  - status: 404
    url: https://www.sprpainrelief.com/llms.txt
  - status: 404
    url: https://www.sprpainrelief.com/graphql
  - status: 0
    url: https://api.sprtherapeutics.com/
  reason: not-a-software-company
  state: none
created: '2026-08-29'
description: 'SPR Therapeutics, Inc. is a Cleveland, Ohio medical device company that develops and commercializes the SPRINT Peripheral Nerve Stimulation (PNS) System, a non-opioid, minimally invasive percutaneous therapy for chronic and acute pain. SPRINT is the only percutaneous PNS device FDA-cleared for both chronic and acute pain that does not require permanent implantation: leads are placed in an outpatient procedure without surgery, incisions or anesthesia and deliver up to 60 days of therapy. The company was acquired by Medtronic plc on 2026-07-16 for $650 million and now operates within the Medtronic Neuromodulation Operating Unit. SPR is a device manufacturer rather than a software vendor: it publishes no public API, developer portal, SDK or machine-readable contract. Its only software surfaces are the consumer SPRINT PNS Patient App and the credentialed SPRcare provider reimbursement portal, neither of which exposes a public integration.'
image: https://www.sprpainrelief.com/sites/default/files/styles/meta/public/2024-11/Banner.jpg
layout: provider
modified: '2026-08-29'
name: SPR Therapeutics
nav: Providers
network: true
overview: 'SPR Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Neuromodulation, and Pain Management.


  SPR Therapeutics'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SPR Therapeutics Domain Security
  slug: spr-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spr-therapeutics
tags:
- Company
- Medical Devices
- Healthcare
- Neuromodulation
- Pain Management
- Neurotechnology
- Medical Technology
website: https://www.sprpainrelief.com/
---
