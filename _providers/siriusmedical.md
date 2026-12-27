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
- group: other
  href: https://artifacts.apis.io/siriusmedical/hosts/siriusmedical-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/siriusmedical-hosts.yml
- group: other
  href: https://artifacts.apis.io/siriusmedical/vendors/siriusmedical-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/siriusmedical-vendors.yml
- group: auth
  href: https://artifacts.apis.io/siriusmedical/security/siriusmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siriusmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sirius-medical.com
- group: company
  title: ''
  type: Blog
  url: https://www.sirius-medical.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.sirius-medical.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.sirius-medical.com/support
- group: other
  title: ''
  type: KnowledgeBase
  url: https://www.sirius-medical.com/knowledge-base
- group: operate
  title: ''
  type: Contact
  url: https://www.sirius-medical.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.sirius-medical.com/careers
- group: company
  title: ''
  type: About
  url: https://www.sirius-medical.com/our-story
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sirius-medical.com/sirius-medical-privacy-policy?hsLang=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sirius-medical.com/hubfs/001098-Sirius-Medical-Terms-of-Delivery-v1.0.pdf?hsLang=en
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sirius-medical
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SiriusMedical
coverage:
  checked: '2026-12-24'
  detail: Sirius Medical sells the Pintuition magnetic seed localization hardware for breast surgery; its HubSpot-hosted site and 115KB sitemap list no developer, API or documentation pages, and no contract was found on www.sirius-medical.com or in the empty github.com/Sirius-Medical org.
  evidence:
  - status: 200
    url: https://www.sirius-medical.com
  - status: 200
    url: https://www.sirius-medical.com/sitemap.xml
  - status: 404
    url: https://www.sirius-medical.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-21'
description: Sirius Medical (Sirius Medical Systems B.V., headquartered at High Tech Campus Eindhoven, the Netherlands, with a US office, Sirius Medical Systems Inc., in Scottsdale, Arizona) is a medical-device company that makes the Pintuition System, a wire-free, non-radioactive magnetic seed localization technology for breast surgery that provides real-time distance and direction navigation plus on-target confirmation. No public developer API, documentation portal or API reference was found on its website.
image: https://www.sirius-medical.com/hubfs/Experience%20the%20Pintuition%C2%AE%20System.jpg
layout: provider
modified: '2026-12-24'
name: Sirius Medical
nav: Providers
network: true
overview: 'Sirius Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Breast Cancer, and Surgical Localization.


  Sirius Medical''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sirius Medical Domain Security
  slug: siriusmedical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: siriusmedical
tags:
- Company
- Medical Devices
- Healthcare
- Breast Cancer
- Surgical Localization
- Oncology
- Medical Technology
website: https://www.sirius-medical.com
---
