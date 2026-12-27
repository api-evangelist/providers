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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Build small in-editor apps that interact with the Framer Editor and CMS. Plugins can read and modify the canvas, manage CMS collections and items, register UI panels, and call out to external services
  name: Framer Plugin API
  slug: framer-plugin-api
- description: Author custom React components with visual property controls (PropertyControls) so designers can use them on the canvas. Used to render anything from custom widgets to data-driven UI within Framer sit
  name: Framer Code Components API
  slug: framer-code-components
- description: Higher-order-component-style overrides that modify Layer/Component properties at runtime — used for state, animation, data binding, and behavior.
  name: Framer Code Overrides API
  slug: framer-code-overrides
- description: Lets developers expose external API endpoints inside Framer so designers can bind site content to them without writing code. Used for things like dynamic CMS sources, third-party data, and form submis
  name: Framer Fetch
  slug: framer-fetch
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://www.framer.com/stories/
- group: auth
  href: https://artifacts.apis.io/framer/security/framer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/framer-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/framer/security/framer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/framer-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/framer
- group: company
  title: ''
  type: Website
  url: https://www.framer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.framer.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.framer.com/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/framer
- group: commercial
  href: https://artifacts.apis.io/framer/plans/framer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/framer-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/framer/rate-limits/framer-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/framer-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/framer/finops/framer-finops.yml
  title: ''
  type: FinOps
  url: finops/framer-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.framer.com/marketplace/
- group: other
  title: ''
  type: ProductPage
  url: https://www.framer.com/cms
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/framer/plugins
created: '2026-05-08'
description: 'Framer is a design tool and CMS for shipping production websites without code. The Framer developer surface is centred on in-editor extensibility: the Plugin API for building tools that interact with the Framer Editor and CMS, Code Components for custom React components, Code Overrides for HOC-style mutations, and Fetch for letting designers wire site content to external APIs without code. Framer does not publish a general-purpose REST API for site management at the time of reconciliation.'
finops:
- has_sources: true
  method: generated
  name: Framer Finops
  primary_unit: ''
  service_category: Productivity
  slug: framer-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/framer.png
layout: provider
modified: '2026-10-06'
name: Framer
nav: Providers
network: true
overview: 'Framer is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Productivity, Design, No-Code, Web Design, and Software-as-a-Service.


  Framer''s developer surface includes engineering blog, pricing, GitHub presence, and 11 more developer resources.'
plans:
- name: Framer Plans Pricing
  plan_count: 6
  slug: framer-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Framer Rate Limits
  slug: framer-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/framer/framer-2026-06-20T181511.png
security:
- kind: domain-security
  name: Framer Domain Security
  slug: framer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Framer Vulnerability Disclosure
  slug: framer-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: framer
tags:
- Productivity
- Design
- No-Code
- Web Design
- Software-as-a-Service
website: https://www.framer.com/
---
