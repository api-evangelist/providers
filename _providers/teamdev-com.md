---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/teamdev-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://teamdev.com/cvd-policy/
- group: auth
  href: https://artifacts.apis.io/teamdev-com/authentication/teamdev-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamdev-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/teamdev-com/lifecycle/teamdev-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/teamdev-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/teamdev-com/llms/teamdev-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamdev-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/teamdev-com/well-known/teamdev-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teamdev-com-security.txt
- group: agent
  href: https://artifacts.apis.io/teamdev-com/well-known/teamdev-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamdev-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/teamdev-com/hosts/teamdev-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamdev-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamdev-com/vendors/teamdev-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teamdev-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teamdev.com/terms-and-privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://teamdev.com/mobrowser/blog/category/guides/
- group: company
  title: ''
  type: Blog
  url: https://teamdev.com/mobrowser/blog/category/stories/
- group: auth
  href: https://artifacts.apis.io/teamdev-com/security/teamdev-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teamdev-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teamdev-com/security/teamdev-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamdev-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamdev.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.teamdev.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: TeamDev Ltd. is a software development company based in Ukraine and Estonia, offering cross‑platform libraries and frameworks such as JxBrowser, DotNetBrowser, MōBrowser, and Spine. Their products enable integration of Chromium browsers, .NET UI components, TypeScript desktop apps, and domain‑driven design frameworks into Java and .NET applications. The company provides commercial support, consulting, and training for developers building modern desktop and cloud software.
image: https://teamdev.com/images/opengraph/company-og.jpeg
layout: provider
modified: '2026-11-25'
name: TeamDev
nav: Providers
network: true
overview: 'TeamDev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Browser Integration, Java Libraries, Cross‑Platform Development, and Software Engineering Services.


  TeamDev''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 14.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TeamDev Authentication
  slug: teamdev-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TeamDev Domain Security
  slug: teamdev-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TeamDev Vulnerability Disclosure
  slug: teamdev-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: teamdev-com
tags:
- Browser Integration
- Java Libraries
- Cross‑Platform Development
- Software Engineering Services
website: https://teamdev.com/
---
