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
- group: design
  href: https://artifacts.apis.io/clara-co/conformance/clara-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clara-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clara-co/llms/clara-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clara-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/clara-co/well-known/clara-co-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clara-co-help-security.txt
- group: agent
  href: https://artifacts.apis.io/clara-co/well-known/clara-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clara-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/clara-co/hosts/clara-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clara-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/clara-co/vendors/clara-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clara-co-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.clara.co/
- group: auth
  href: https://artifacts.apis.io/clara-co/security/clara-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clara-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clara.co
- group: commercial
  title: ''
  type: Pricing
  url: https://clara.co/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://clara.co/get-started/enquire-now
- group: operate
  title: ''
  type: Support
  url: https://clara.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clara.co/info/terms-and-privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clara.co/info/terms-and-privacy-policy
- group: other
  href: https://artifacts.apis.io/clara-co/privacy/clara-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clara-co-privacy-policy.yml
coverage:
  checked: '2026-10-25'
  detail: The Clara website provides no machine‑readable API specification despite having a developer portal link.
  evidence:
  - status: 200
    url: https://clara.co
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-25'
description: Clara provides seamless digital formation services for companies, offering incorporation, equity management, data room, and visa solutions across multiple jurisdictions. The platform serves startups, investors, SMEs, and legal advisors with tools for company formation, equity management, data room access, and specialized visa programs such as ADGM, DIFC, BVI, Cayman, and Golden Visa. Clara also offers pricing transparency, partner integrations, and a knowledge hub to help businesses navigate legal and financial processes efficiently.
layout: provider
modified: '2026-10-25'
name: Clara
nav: Providers
network: true
overview: 'Clara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Legal Tech, Incorporation, and Equity Management.


  Clara''s developer surface includes documentation, pricing, getting-started guide, support, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 18.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clara-co/clara-co-2026-11-03T124259.png
security:
- kind: domain-security
  name: Clara Domain Security
  slug: clara-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clara-co
tags:
- Company
- Fintech
- Legal Tech
- Incorporation
- Equity Management
website: https://clara.co
---
