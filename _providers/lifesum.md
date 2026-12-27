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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lifesum/mcp/lifesum-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lifesum-mcp.yml
- group: other
  href: https://artifacts.apis.io/lifesum/hosts/lifesum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifesum-hosts.yml
- group: other
  href: https://artifacts.apis.io/lifesum/vendors/lifesum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lifesum-vendors.yml
- group: build
  href: https://artifacts.apis.io/lifesum/packages/lifesum-packages.yml
  title: ''
  type: SDKs
  url: packages/lifesum-packages.yml
- group: start
  title: ''
  type: Login
  url: https://account.lifesum.com/en/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://help.lifesum.com/
- group: company
  title: ''
  type: Website
  url: https://lifesum.com/
- group: operate
  title: ''
  type: Support
  url: https://help.lifesum.com/en/
- group: company
  title: ''
  type: Blog
  url: https://lifesum.com/nutrition-explained/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lifesum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifesum.com/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lifesum.com/policy
- group: company
  title: ''
  type: Press
  url: https://lifesum.com/press/
- group: operate
  title: ''
  type: Contact
  url: https://lifesum.com/contact/
- group: auth
  href: https://artifacts.apis.io/lifesum/security/lifesum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifesum-domain-security.yml
- group: build
  href: https://artifacts.apis.io/lifesum/packages/lifesum-packages.yml
  title: ''
  type: Packages
  url: packages/lifesum-packages.yml
- group: commercial
  href: https://artifacts.apis.io/lifesum/terms/lifesum-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lifesum-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lifesum/privacy/lifesum-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lifesum-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lifesum/eligibility/lifesum-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lifesum-eligibility.yml
coverage:
  checked: '2026-12-10'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is available despite accessible website and docs.
  evidence:
  - status: 403
    url: https://api.lifesum.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Lifesum is a Stockholm-based digital health company whose consumer mobile application helps people improve their well-being through food logging, calorie and macronutrient tracking, personalized meal plans, recipes, and habit building. Backed by Balderton Capital, the company operates a subscription business-to-consumer product across iOS and Android in a dozen languages. As of this profile Lifesum publishes no public developer program, API documentation, or partner API portal, so this entry is an identity-only company record in the API Evangelist network rather than an API profile.
image: https://lifesum.com/public/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at help.lifesum.com.
  name: Lifesum MCP Server
  slug: lifesum-mcp-yml
modified: '2026-07-19'
name: Lifesum
nav: Providers
network: true
overview: 'Lifesum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Nutrition, Fitness, and Wellness.


  Lifesum''s developer surface includes documentation, support, engineering blog, and 16 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 18.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.52
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 18.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifesum/lifesum-2026-07-25T225048.png
security:
- kind: domain-security
  name: Lifesum Domain Security
  slug: lifesum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lifesum
tags:
- Company
- Health
- Nutrition
- Fitness
- Wellness
- Mobile App
- Consumer
- Food Tracking
website: https://lifesum.com/
---
