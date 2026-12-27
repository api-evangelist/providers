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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/partner-therapeutics/hosts/partner-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/partner-therapeutics-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.partnertx.com/
- group: company
  title: ''
  type: Website
  url: https://www.partnertx.com/
- group: auth
  href: https://artifacts.apis.io/partner-therapeutics/security/partner-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partner-therapeutics-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.partnertx.com/about-us/
- group: other
  title: ''
  type: Leadership
  url: https://www.partnertx.com/leadership/
- group: company
  title: ''
  type: Newsroom
  url: https://www.partnertx.com/news/
- group: other
  title: ''
  type: RSSFeed
  url: https://www.partnertx.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.partnertx.com/contact-information/
- group: other
  title: ''
  type: MedicalInquiries
  url: https://www.partnertx.com/medical-inquiries/
- group: auth
  title: ''
  type: Compliance
  url: https://www.partnertx.com/compliance/
- group: company
  title: ''
  type: Careers
  url: https://careers.partnertx.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.partnertx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.partnertx.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/partner-therapeutics
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PartnerTx
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/partnertherapeutics/
coverage:
  checked: '2026-12-23'
  detail: Partner Therapeutics' WordPress corporate site (www.partnertx.com) publishes product, news and medical-inquiry pages but no developer portal, API docs or contract; the only machine surface is the default WordPress wp-json CMS endpoint advertised in its Link header, and spec paths such as /openapi.json return 404.
  evidence:
  - status: 200
    url: https://www.partnertx.com/
  - status: 404
    url: https://www.partnertx.com/openapi.json
  - status: 404
    url: https://www.partnertx.com/swagger.json
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Partner Therapeutics, Inc. (PTx) is an integrated biotechnology company headquartered in Lexington, Massachusetts, with operations in Lynnwood, Washington. It develops and commercializes late-stage therapeutics to improve outcomes in cancer and other serious diseases, including LEUKINE (sargramostim, rhu GM-CSF) and BIZENGRI (zenocutuzumab-zbco) for NRG1 fusion-positive cancers, and develops host-directed treatments for global health security threats. No public developer API is published on its corporate site.
image: https://www.partnertx.com/wp-content/uploads/2025/08/25Ret.png
layout: provider
modified: '2026-12-23'
name: Partner Therapeutics
nav: Providers
network: true
overview: 'Partner Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Healthcare.


  Partner Therapeutics'' developer surface includes documentation, support, and 15 more developer resources.'
plans:
- name: Partner Therapeutics Plans Pricing
  plan_count: 0
  slug: partner-therapeutics-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Partner Therapeutics Rate Limits
  slug: partner-therapeutics-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Partner Therapeutics Domain Security
  slug: partner-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: partner-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Healthcare
- Life Sciences
- Global Health Security
website: https://www.partnertx.com/
---
