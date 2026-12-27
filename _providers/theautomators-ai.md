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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/theautomators-ai/plans/theautomators-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theautomators-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/theautomators-ai/llms/theautomators-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theautomators-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/theautomators-ai/well-known/theautomators-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theautomators-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/theautomators-ai/hosts/theautomators-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theautomators-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/theautomators-ai/vendors/theautomators-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theautomators-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theautomators.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theautomators.ai/privacy/
- group: start
  title: ''
  type: Login
  url: https://dashboard.theautomators.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.theautomators.ai/
- group: auth
  href: https://artifacts.apis.io/theautomators-ai/security/theautomators-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theautomators-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theautomators.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://theautomators.ai/services/
- group: commercial
  title: ''
  type: Pricing
  url: https://theautomators.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://theautomators.ai/blog/
- group: operate
  title: ''
  type: Contact
  url: https://theautomators.ai/contact/
- group: company
  title: ''
  type: About
  url: https://theautomators.ai/about/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite accessible developer portal.
  evidence:
  - status: 0
    url: https://api.theautomators.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: The Automators is an AI automation agency based in Calgary, Canada, offering custom AI agent development, operating systems, marketing, consulting, training, web and mobile development, and industry‑specific solutions. They help businesses automate workflows, integrate AI agents, and build AI‑driven applications across sectors such as healthcare, finance, manufacturing, logistics, and e‑commerce, emphasizing measurable ROI and 24/7 system uptime.
image: https://theautomators.ai/opengraph-image?cc7b72af734980de
layout: provider
modified: '2026-11-26'
name: The Automators
nav: Providers
network: true
overview: 'The Automators is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Agency, Calgary, and Enterprise.


  The Automators'' developer surface includes documentation, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: The Automators Plans Pricing
  plan_count: 4
  slug: theautomators-ai-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 22.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Automators Domain Security
  slug: theautomators-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theautomators-ai
tags:
- Artificial Intelligence
- Automation
- Agency
- Calgary
- Enterprise
website: https://theautomators.ai/
---
