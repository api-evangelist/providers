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
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/banner-technologies/well-known/banner-technologies-withbanner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/banner-technologies-withbanner-security.txt
- group: company
  title: ''
  type: Newsroom
  url: https://withbanner.com/home/press/happyco-acquires-banner-technologies
- group: agent
  href: https://artifacts.apis.io/banner-technologies/llms/banner-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banner-technologies-llms.txt
- group: other
  href: https://artifacts.apis.io/banner-technologies/a2a/banner-technologies-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/banner-technologies-a2a.yml
- group: auth
  href: https://artifacts.apis.io/banner-technologies/well-known/banner-technologies-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/banner-technologies-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/banner-technologies/well-known/banner-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banner-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/banner-technologies/hosts/banner-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banner-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/banner-technologies/vendors/banner-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banner-technologies-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://withbanner.statuspage.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://withbanner.com/home/solutions/developers
- group: auth
  href: https://artifacts.apis.io/banner-technologies/security/banner-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banner-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withbanner.com/home
- group: commercial
  href: https://artifacts.apis.io/banner-technologies/terms/banner-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/banner-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/banner-technologies/privacy/banner-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banner-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/banner-technologies/eligibility/banner-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/banner-technologies-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/banner-technologies/data-license/banner-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/banner-technologies-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://withbanner.com/.well-known/agent-skills/index.json
- group: docs
  title: ''
  type: Documentation
  url: https://withbanner.com/home/guides
- group: operate
  title: ''
  type: Support
  url: https://withbanner.com/home/contact
- group: company
  title: ''
  type: Blog
  url: https://withbanner.com/home/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withbanner.com/home/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withbanner.com/home/privacy
coverage:
  checked: '2026-09-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API or docs hosts.
  evidence:
  - status: unreachable
    url: https://api.withbanner.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Banner Technologies provides a real‑estate CapEx management platform for owners and operators, enabling unified planning, execution, and tracking of capital expenditure projects across multifamily, commercial, and developer portfolios. The solution replaces spreadsheets with a purpose‑built operating system, offering financial and project management tools, case studies, and a demo experience to streamline budgeting and execution.
image: https://withbanner.com/home/images/Banner-opengraph.png
layout: provider
modified: '2026-09-27'
name: Banner Technologies
nav: Providers
network: true
overview: 'Banner Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Cap EX, Software-as-a-Service, and Property Management.


  Banner Technologies'' developer surface includes documentation, support, engineering blog, and 19 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 23.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/banner-technologies/banner-technologies-2026-10-11T101530.png
security:
- kind: domain-security
  name: Banner Technologies Domain Security
  slug: banner-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: banner-technologies
tags:
- Company
- Real Estate
- Cap EX
- Software-as-a-Service
- Property Management
website: https://withbanner.com/home
---
