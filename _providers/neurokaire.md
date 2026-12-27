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
  href: https://artifacts.apis.io/neurokaire/hosts/neurokaire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neurokaire-hosts.yml
- group: other
  href: https://artifacts.apis.io/neurokaire/vendors/neurokaire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neurokaire-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.neurokaire.com/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neurokaire.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.neurokaire.com/news/extreme-tech-startup-spotlight-genetika
- group: auth
  href: https://artifacts.apis.io/neurokaire/security/neurokaire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurokaire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neurokaire.com/
coverage:
  checked: '2026-12-17'
  detail: The developer portal at https://welcome.neurokaire.com renders documentation via JavaScript, providing no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://welcome.neurokaire.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: NeuroKaire is a precision neuroscience company that leverages AI and cellular modeling to provide biological insight for personalized antidepressant selection. By analyzing patients' brain and blood cell data, NeuroKaire aims to reduce trial‑and‑error in depression treatment, offering clinicians measurable biomarkers to guide therapy decisions and improve outcomes.
image: https://cdn.prod.website-files.com/653b65b06b9ed742165dd13e/6651cc971446946142adcec4_Open%20Graph.png
layout: provider
modified: '2026-12-16'
name: NeuroKaire
nav: Providers
network: true
overview: 'NeuroKaire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Mental Health, Artificial Intelligence, Diagnostics, and Personalized Medicine.


  NeuroKaire''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 12.1
      score: 6.0
      weight: 0.15
    base: 8.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NeuroKaire Domain Security
  slug: neurokaire-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: neurokaire
tags:
- Healthcare
- Mental Health
- Artificial Intelligence
- Diagnostics
- Personalized Medicine
- Biotechnology
website: https://www.neurokaire.com/
---
