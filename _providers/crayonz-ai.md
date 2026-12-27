---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Crayonz Agentic Access
  operation_count: 13
  slug: crayonz-ai-agentic-access
  summary_line: 13 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.crayonz.ai
  baseurl_source: declared
  description: Print-ready design generation, garment mockups, printability scoring
  name: Crayonz Design Pipeline API
  slug: crayonz-ai-design-pipeline-api
- baseURL: https://api.crayonz.ai
  baseurl_source: declared
  description: List and fetch designs your key has generated
  name: Crayonz Designs API
  slug: crayonz-ai-designs-api
- baseURL: https://api.crayonz.ai
  baseurl_source: declared
  description: Model and product photoshoots from a design or mockup
  name: Crayonz Photoshoot API
  slug: crayonz-ai-photoshoot-api
- baseURL: https://api.crayonz.ai
  baseurl_source: declared
  description: Async try-on rendering, variations, sizing, outfit coordination
  name: Crayonz Virtual Try-On API
  slug: crayonz-ai-virtual-try-on-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/crayonz-ai/capabilities/crayonz-ai-capability-edges.yml
  title: Crayonz Business Capability Map
  type: CapabilityMap
  url: capabilities/crayonz-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crayonz-ai/agentic-access/crayonz-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crayonz-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/crayonz-ai/rate-limits/crayonz-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crayonz-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crayonz-ai/plans/crayonz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crayonz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crayonz-ai/rules/crayonz-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/crayonz-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/crayonz-ai/vocabulary/crayonz-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crayonz-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/crayonz-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crayonz-ai/components/crayonz-ai-components.yml
  title: ''
  type: Components
  url: components/crayonz-ai-components.yml
- group: operate
  href: https://artifacts.apis.io/crayonz-ai/changelog/crayonz-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crayonz-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/crayonz-ai/conventions/crayonz-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crayonz-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/crayonz-ai/sandbox/crayonz-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crayonz-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/crayonz-ai/lifecycle/crayonz-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crayonz-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crayonz-ai/errors/crayonz-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crayonz-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crayonz-ai/conformance/crayonz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crayonz-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/crayonz-ai/overlays/crayonz-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crayonz-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/crayonz-ai/llms/crayonz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crayonz-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/crayonz-ai/mcp/crayonz-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crayonz-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crayonz-ai/mcp/crayonz-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crayonz-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crayonz-ai/well-known/crayonz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crayonz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/crayonz-ai/hosts/crayonz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crayonz-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/crayonz-ai/integrations/crayonz-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crayonz-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crayonz-ai/vendors/crayonz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crayonz-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/crayonz-ai/packages/crayonz-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/crayonz-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/crayonz-ai/packages/crayonz-ai-packages.yml
  title: ''
  type: Packages
  url: packages/crayonz-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/crayonz-ai/authentication/crayonz-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crayonz-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crayonz-ai/security/crayonz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crayonz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crayonz.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://crayonz.ai/api
- group: docs
  title: ''
  type: Documentation
  url: https://crayonz.ai/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://crayonz.ai/api/docs
- group: build
  title: ''
  type: PostmanCollection
  url: https://crayonz.ai/api/postman
- group: start
  title: ''
  type: SignUp
  url: https://crayonz.ai/api-console
- group: commercial
  title: ''
  type: Pricing
  url: https://crayonz.ai/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crayonz.ai/
- group: company
  title: ''
  type: Blog
  url: https://crayonz.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://crayonz.ai/contact
- group: operate
  title: ''
  type: FAQ
  url: https://crayonz.ai/faq
- group: company
  title: ''
  type: About
  url: https://crayonz.ai/about
- group: company
  title: ''
  type: Careers
  url: https://crayonz.ai/careers
- group: agent
  title: ''
  type: LLMsTxt
  url: https://crayonz.ai/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crayonz.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crayonz.ai/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/crayonz.ai/
- group: commercial
  href: https://artifacts.apis.io/crayonz-ai/terms/crayonz-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crayonz-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crayonz-ai/privacy/crayonz-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crayonz-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crayonz-ai/eligibility/crayonz-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crayonz-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crayonz-ai/ai-preferences/crayonz-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crayonz-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crayonz-ai/data-license/crayonz-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crayonz-ai-data-license.yml
created: '2026-11-04'
description: Crayonz (crayonz.ai) is an AI-powered custom apparel and merch platform and marketplace, a brand operated by Aivolvix Private Limited, a registered Indian company headquartered in Bhilai, Chhattisgarh. Buyers upload a photo, logo or artwork, or describe an idea and AI draws it, place it on t-shirts, hoodies, caps, mugs or posters in an online studio, and order single pieces with no minimum, delivered across India and to 25 more countries. Independent creators sell original designs on the marketplace, and the Crayonz Developer API exposes print-ready design generation, mockups and virtual try-on over REST, with test keys, credit-based live keys, webhooks, an OpenAPI document and a Postman collection.
image: https://crayonz.ai/logo.png
layout: provider
mcp_servers:
- description: 'Design custom apparel from chat: AI art on tees and hoodies, then a checkout link to buy.'
  name: Crayonz MCP Server
  slug: ai-crayonz-mcp
modified: '2026-11-04'
name: Crayonz
nav: Providers
network: true
overview: 'Crayonz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Design Pipeline API, Designs API, Photoshoot API, and 1 more. Tagged areas include Company, Custom Apparel, Print on Demand, Merchandise, and AI Image Generation.


  The Crayonz catalog on APIs.io includes 1 Spectral governance ruleset.


  Crayonz''s developer surface includes changelog, sandbox, authentication, documentation, API reference, signup flow, pricing, and 41 more developer resources.'
plans:
- name: Crayonz Plans Pricing
  plan_count: 5
  slug: crayonz-ai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Crayonz Rate Limits
  slug: crayonz-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Crayonz API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: crayonz-ai-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.94
  coverage:
    artifact_dirs: 35
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Crayonz Authentication
  slug: crayonz-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Crayonz Domain Security
  slug: crayonz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: design-to-mockup
  slug: crayonz-ai-design-to-mockup
  url: https://artifacts.apis.io/crayonz-ai/skills/crayonz-ai-design-to-mockup.md
- name: photoshoot
  slug: crayonz-ai-photoshoot
  url: https://artifacts.apis.io/crayonz-ai/skills/crayonz-ai-photoshoot.md
- name: virtual-try-on
  slug: crayonz-ai-virtual-try-on
  url: https://artifacts.apis.io/crayonz-ai/skills/crayonz-ai-virtual-try-on.md
slug: crayonz-ai
tags:
- Company
- Custom Apparel
- Print on Demand
- Merchandise
- AI Image Generation
- Design
- Marketplace
- E-Commerce
- India
website: https://crayonz.ai/
---
