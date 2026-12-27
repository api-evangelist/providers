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
  href: https://artifacts.apis.io/tango-therapeutics/hosts/tango-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tango-therapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tango-therapeutics/security/tango-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tango-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tangotx.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.tangotx.com/investor-relations
- group: operate
  title: ''
  type: PressReleases
  url: https://ir.tangotx.com/news-events/news-releases
- group: operate
  title: ''
  type: Contact
  url: https://www.tangotx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tangotx.com/data-privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.tangotx.com/cookie-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.tangotx.com/join-us/
- group: other
  title: ''
  type: Leadership
  url: https://www.tangotx.com/leadership/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tango-therapeutics
created: '2026-12-23'
description: Tango Therapeutics, Inc. is a Boston, Massachusetts precision oncology company (201 Brookline Ave) that applies the principle of synthetic lethality to discover and develop genetically targeted cancer medicines. Its pipeline includes PRMT5 programs such as the oral PRMT5 inhibitor vopimetostat, being studied in clinical trials including a combination study with Erasca. The company is publicly traded and publishes investor relations, SEC filings and news releases at ir.tangotx.com. No public developer API, developer portal or API documentation was found on its website.
image: https://www.tangotx.com/wp-content/uploads/logo_footer.png
layout: provider
modified: '2026-12-24'
name: Tango Therapeutics
nav: Providers
network: true
overview: Tango Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Oncology, Precision Medicine, and Synthetic Lethality.
random_paper: 39
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tango Therapeutics Domain Security
  slug: tango-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tango-therapeutics
tags:
- Company
- Biotechnology
- Oncology
- Precision Medicine
- Synthetic Lethality
- Drug Discovery
- Pharmaceuticals
- Public Company
website: https://www.tangotx.com/
---
