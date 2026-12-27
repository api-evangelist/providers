---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: TallyPrime provides a developer portal with documentation but no publicly available machine‑readable API contract.
  name: TallyPrime API
  slug: tallyprime-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/tallyprime/vendors/tallyprime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tallyprime-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/tallyprime/plans/tallyprime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tallyprime-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tallyprime/llms/tallyprime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tallyprime-llms.txt
- group: other
  href: https://artifacts.apis.io/tallyprime/hosts/tallyprime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tallyprime-hosts.yml
- group: build
  href: https://artifacts.apis.io/tallyprime/packages/tallyprime-packages.yml
  title: ''
  type: SDKs
  url: packages/tallyprime-packages.yml
- group: build
  href: https://artifacts.apis.io/tallyprime/packages/tallyprime-packages.yml
  title: ''
  type: Packages
  url: packages/tallyprime-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tallysolutions.com/
- group: start
  title: ''
  type: SignUp
  url: https://tallysolutions.com/business-guides/register-proprietorship-firm-india/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TallySolutions
- group: auth
  href: https://artifacts.apis.io/tallyprime/security/tallyprime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tallyprime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tallysolutions.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tallysolutions.com/
- group: docs
  title: ''
  type: APIReference
  url: https://tallysolutions.com/tallyprime-api-explorer/
- group: start
  title: ''
  type: GettingStarted
  url: https://tallysolutions.com/tallyprime-getting-started/
- group: operate
  title: ''
  type: Support
  url: https://tallysolutions.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://tallysolutions.com/blogs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tallysolutions.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tallysolutions.com/privacy-policy/
coverage:
  checked: '2026-11-17'
  detail: Developer portal pages are rendered via JavaScript and do not expose a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.tallysolutions.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Tally (TallyPrime) provides business management software for small and medium enterprises, offering accounting, inventory, tax compliance, and integrated banking solutions. Based in India, the platform helps SMBs streamline operations, automate financial processes, and access cloud services. The company also offers a developer hub with APIs for customization and integration, supporting extensions, data exchange, and marketplace tools.
image: https://resources.tallysolutions.com/wp-content/uploads/2020/05/Website-min.jpg
layout: provider
modified: '2026-11-16'
name: Tally (TallyPrime)
nav: Providers
network: true
overview: 'Tally (TallyPrime) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Small Business, Business Software, India, and Developer Hub.


  Tally (TallyPrime)''s developer surface includes signup flow, API reference, getting-started guide, support, engineering blog, and 13 more developer resources.'
plans:
- name: Tally (TallyPrime) Plans Pricing
  plan_count: 8
  slug: tallyprime-plans-pricing
random_paper: 11
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 27.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 27.1
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tally (TallyPrime) Domain Security
  slug: tallyprime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tallyprime
tags:
- Accounting
- Small Business
- Business Software
- India
- Developer Hub
website: https://tallysolutions.com/
---
