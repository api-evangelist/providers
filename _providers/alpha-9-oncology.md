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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alpha-9-oncology/security/alpha-9-oncology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alpha-9-oncology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.a9oncology.com/
- group: company
  title: News & Events
  type: Blog
  url: https://www.a9oncology.com/news/
- group: operate
  title: Contact
  type: Support
  url: https://www.a9oncology.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.a9oncology.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.a9oncology.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alpha9tx/
- group: company
  title: ''
  type: Website
  url: https://a9oncology.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alpha9tx
- group: commercial
  href: https://artifacts.apis.io/alpha-9-oncology/terms/alpha-9-oncology-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alpha-9-oncology-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alpha-9-oncology/privacy/alpha-9-oncology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alpha-9-oncology-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alpha-9-oncology/eligibility/alpha-9-oncology-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alpha-9-oncology-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alpha-9-oncology/ai-preferences/alpha-9-oncology-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alpha-9-oncology-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alpha-9-oncology/data-license/alpha-9-oncology-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alpha-9-oncology-data-license.yml
created: '2026-07-17'
description: Alpha-9 Oncology is a clinical-stage radiopharmaceutical company that spun out of the University of British Columbia and BC Cancer in 2019 to develop a portfolio of targeted cancer therapies. Alpha-9 engineers bespoke radiopharmaceutical molecules — optimizing the binder, linker, chelator, and radioisotope — to deliver radiation directly to tumor cells while limiting exposure to healthy tissue. The company operates purpose-built research facilities in Vancouver, BC and Boston, MA, and in October 2024 raised an oversubscribed $175M Series C led by Lightspeed Venture Partners and Ascenta Capital to advance its clinical pipeline. Alpha-9 is a drug developer and does not currently publish a public developer API; this profile captures its company identity and public-web surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alpha-9-oncology.png
layout: provider
modified: '2026-07-17'
name: Alpha-9 Oncology
nav: Providers
network: true
overview: 'Alpha-9 Oncology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Oncology, Radiopharmaceuticals, and Biotechnology.


  Alpha-9 Oncology''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 11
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
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alpha-9-oncology/alpha-9-oncology-2026-07-25T195753.png
security:
- kind: domain-security
  name: Alpha-9 Oncology Domain Security
  slug: alpha-9-oncology-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alpha-9-oncology
tags:
- Company
- Healthcare
- Oncology
- Radiopharmaceuticals
- Biotechnology
- Cancer Therapy
- Clinical Stage
- Drug Development
website: https://www.a9oncology.com/
---
