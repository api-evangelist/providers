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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/convatecgroup/well-known/convatecgroup-convatecgroup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/convatecgroup-convatecgroup-security.txt
- group: auth
  href: https://artifacts.apis.io/convatecgroup/security/convatecgroup-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/convatecgroup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/convatecgroup/well-known/convatecgroup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/convatecgroup-security.txt
- group: agent
  href: https://artifacts.apis.io/convatecgroup/well-known/convatecgroup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convatecgroup-well-known.yml
- group: other
  href: https://artifacts.apis.io/convatecgroup/hosts/convatecgroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convatecgroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/convatecgroup/vendors/convatecgroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convatecgroup-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convatecgroup.com/legal-notice/
- group: start
  title: ''
  type: SignUp
  url: https://www.convatecgroup.com/investors/shareholder-centre/sign-up-for-updates/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convatecgroup.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.convatecgroup.com/media/fact-sheet/
- group: auth
  href: https://artifacts.apis.io/convatecgroup/security/convatecgroup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/convatecgroup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/convatecgroup/security/convatecgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convatecgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convatecgroup.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://convatecgroup.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Convatec Group is a global medical technology company that develops, manufactures and markets a broad range of innovative products and services for people with chronic health conditions. Their portfolio includes advanced wound care, ostomy, continence and infusion care solutions, aimed at improving quality of life for patients and supporting healthcare providers worldwide. The company operates across multiple regions, delivering integrated care solutions and focusing on research, development, and patient-centered outcomes.
layout: provider
modified: '2026-12-13'
name: Convatec Group
nav: Providers
network: true
overview: 'Convatec Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical, Healthcare, Medical Technology, Devices, and Chronic Care.


  Convatec Group''s developer surface includes signup flow and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 12.1
      score: 18.3
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Convatec Group Domain Security
  slug: convatecgroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Convatec Group Vulnerability Disclosure
  slug: convatecgroup-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: convatecgroup
tags:
- Medical
- Healthcare
- Medical Technology
- Devices
- Chronic Care
- Company
website: https://convatecgroup.com
---
