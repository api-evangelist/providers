---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Design system tools API providing access to DS Manager, Figma kits, Pro Blocks, and Agent Skills.
  name: Shadcn Design API
  slug: shadcn-design-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/shadcndesign-com/plans/shadcndesign-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shadcndesign-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/shadcndesign-com/cli/shadcndesign-com-cli.yml
  title: ''
  type: CLI
  url: cli/shadcndesign-com-cli.yml
- group: design
  href: https://artifacts.apis.io/shadcndesign-com/conformance/shadcndesign-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shadcndesign-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shadcndesign-com/llms/shadcndesign-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shadcndesign-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/shadcndesign-com/well-known/shadcndesign-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shadcndesign-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shadcndesign-com/hosts/shadcndesign-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shadcndesign-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shadcndesign-com/vendors/shadcndesign-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shadcndesign-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shadcndesign.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.shadcndesign.com/help
- group: operate
  title: ''
  type: Roadmap
  url: https://www.shadcndesign.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shadcndesign.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shadcndesign.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.shadcndesign.com/pro-blocks/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.shadcndesign.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.shadcndesign.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shadcndesign.com/docs/ds-manager-quickstart
- group: auth
  href: https://artifacts.apis.io/shadcndesign-com/security/shadcndesign-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shadcndesign-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shadcndesign.com/
coverage:
  checked: '2026-11-24'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.shadcndesign.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shadcn Design provides a suite of design system tools for the shadcn/ui ecosystem, including DS Manager, Figma kits, Pro Blocks, and Agent Skills. Their platform offers visual editors, component libraries, and templates to streamline UI development for React and Figma users. The company serves developers and teams seeking high‑quality, customizable UI components and design assets, with resources such as documentation, blogs, and support channels.
image: https://www.shadcndesign.com/opengraph-image.png?opengraph-image.0la51ac1zjahf.png?dpl=dpl_62757hpjnvnzsotWCcdi3NL8SFyh
layout: provider
modified: '2026-11-24'
name: shadcn Design
nav: Providers
network: true
overview: 'shadcn Design is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design Systems, UI Components, AI Tools, and Component Libraries.


  shadcn Design''s developer surface includes CLI, support, pricing, documentation, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: shadcn Design Plans Pricing
  plan_count: 3
  slug: shadcndesign-com-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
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
security:
- kind: domain-security
  name: shadcn Design Domain Security
  slug: shadcndesign-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shadcndesign-com
tags:
- Design Systems
- UI Components
- AI Tools
- Component Libraries
website: https://shadcndesign.com/
---
