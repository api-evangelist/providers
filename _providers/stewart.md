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
  title: ''
  type: Security
  url: https://www.stewart.com/en/vdp\
- group: auth
  href: https://artifacts.apis.io/stewart/well-known/stewart-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stewart-security.txt
- group: agent
  href: https://artifacts.apis.io/stewart/well-known/stewart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stewart-well-known.yml
- group: other
  href: https://artifacts.apis.io/stewart/hosts/stewart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stewart-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stewart.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stewart.com/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.stewart.com/en/news
- group: docs
  title: ''
  type: Documentation
  url: https://developer.stewart.com/
- group: auth
  href: https://artifacts.apis.io/stewart/security/stewart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stewart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stewart/security/stewart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stewart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stewart.com/en/
coverage:
  checked: '2026-12-18'
  detail: Developer portal returns HTML but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://developer.stewart.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Stewart is a trusted title and real estate services company offering title insurance, closing and escrow, and related financial services across the United States. It serves home buyers, sellers, mortgage lenders, real estate agents, developers, and commercial clients, providing comprehensive solutions for property transactions, risk management, and insurance. The company emphasizes technology-driven processes, sustainability, and customer-focused support to streamline real estate closings and protect stakeholder interests.
image: https://www.stewart.com/-/media/images/stewartdotcom/headerlogo.png
layout: provider
modified: '2026-12-18'
name: Stewart
nav: Providers
network: true
overview: 'Stewart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Title Insurance, Closing, Escrow, Underwriting, and Appraisal.


  Stewart''s developer surface includes documentation and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 16.6
      score: 18.7
      weight: 0.15
    base: 12.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.88
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stewart Domain Security
  slug: stewart-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Stewart Vulnerability Disclosure
  slug: stewart-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stewart
tags:
- Title Insurance
- Closing
- Escrow
- Underwriting
- Appraisal
- Real Estate
- Mortgage Lenders
- Title Agents
website: https://www.stewart.com/en/
---
