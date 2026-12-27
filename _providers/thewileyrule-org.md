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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://thewileyrule.org/developers#support
- group: auth
  href: https://artifacts.apis.io/thewileyrule-org/well-known/thewileyrule-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thewileyrule-org-security.txt
- group: agent
  href: https://artifacts.apis.io/thewileyrule-org/well-known/thewileyrule-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thewileyrule-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/thewileyrule-org/hosts/thewileyrule-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thewileyrule-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/thewileyrule-org/vendors/thewileyrule-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thewileyrule-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thewileyrule-org/security/thewileyrule-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thewileyrule-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thewileyrule-org/security/thewileyrule-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thewileyrule-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thewileyrule.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thewileyrule.org/developers
- group: docs
  title: ''
  type: Documentation
  url: https://thewileyrule.org/api/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://thewileyrule.org/api/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thewileyrule.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thewileyrule.org/privacy
coverage:
  checked: '2026-11-26'
  detail: GraphQL endpoint requires authentication (401) and MCP requires POST, blocking contract discovery.
  evidence:
  - status: 401
    url: https://thewileyrule.org/api/graphql
  reason: auth-required
  state: gated
created: '2026-11-26'
description: The Wiley Rule is a national nonprofit focused on food and drug safety. It advocates for rigorous scientific proof of safety and clear labeling before products reach consumers. The organization conducts research, reports on unsafe substances, and works to influence policy and regulation to protect public health.
image: https://thewileyrule.org/og/wiley-rule.png
layout: provider
modified: '2026-11-26'
name: The Wiley Rule
nav: Providers
network: true
overview: 'The Wiley Rule is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Food Safety, Public Health, Research, and Advocacy.


  The Wiley Rule''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 12.1
      score: 18.2
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Wiley Rule Domain Security
  slug: thewileyrule-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: The Wiley Rule Vulnerability Disclosure
  slug: thewileyrule-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thewileyrule-org
tags:
- Non-Profit
- Food Safety
- Public Health
- Research
- Advocacy
website: https://thewileyrule.org/
---
