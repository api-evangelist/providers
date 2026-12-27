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
  href: https://artifacts.apis.io/metr/security/metr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/metr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/metr/well-known/metr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/metr-security.txt
- group: agent
  href: https://artifacts.apis.io/metr/well-known/metr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metr-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metr.org/privacy
- group: other
  title: ''
  type: Leadership
  url: https://metr.org/team/tim-hua/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/METR/
- group: company
  title: ''
  type: Blog
  url: https://metr.org/blog/
- group: auth
  href: https://artifacts.apis.io/metr/security/metr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/metr-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/metr/hosts/metr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/metr-hosts.yml
- group: other
  href: https://artifacts.apis.io/metr/vendors/metr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/metr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/metr/security/metr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metr.org
coverage:
  checked: '2026-12-19'
  detail: OpenAPI spec URLs on metr.org and related hosts all returned 404, and no API documentation host was found.
  evidence:
  - status: 404
    url: https://metr.org/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Metr is an independent research organization focused on evaluating and communicating the risks and capabilities of advanced AI systems. Through detailed risk assessments, model evaluations, and public reports, Metr aims to inform policymakers, developers, and the broader public about AI safety challenges. The team publishes research notes, threat analyses, and policy recommendations, and provides resources such as model evaluation infrastructure and AI capability monitoring tools.
image: https://metr.org/assets/images/logo/og-image-logo.png
layout: provider
modified: '2026-12-15'
name: Metr
nav: Providers
network: true
overview: 'Metr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Research, Safety, and Risk Assessment.


  Metr''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    base: 10.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Metr Domain Security
  slug: metr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Metr Vulnerability Disclosure
  slug: metr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: metr
tags:
- Company
- Artificial Intelligence
- Research
- Safety
- Risk Assessment
website: https://metr.org
---
