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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation referenced but no machine-readable spec found; API is not publicly self‑serve.
  name: OpenSpace API
  slug: openspace-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/openspace/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.openspace.ai/
- group: agent
  href: https://artifacts.apis.io/openspace/llms/openspace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openspace-llms.txt
- group: agent
  href: https://artifacts.apis.io/openspace/well-known/openspace-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openspace-well-known.yml
- group: other
  href: https://artifacts.apis.io/openspace/hosts/openspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openspace-hosts.yml
- group: build
  href: https://artifacts.apis.io/openspace/integrations/openspace-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openspace-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openspace/vendors/openspace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openspace-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.openspace.ai/blog/register-for-waypoint-openspace-customer-summit/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openspace.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.openspace.ai/de/news/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openspace.ai/resources/use-cases/documentation/
- group: auth
  href: https://artifacts.apis.io/openspace/security/openspace-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openspace-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openspace/security/openspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openspace.ai
- group: build
  title: ''
  type: Integrations
  url: https://www.openspace.ai/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.openspace.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openspace.ai/pricing
- group: company
  title: ''
  type: About
  url: https://www.openspace.ai/about
- group: company
  title: ''
  type: Careers
  url: https://www.openspace.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.openspace.ai/contact
- group: operate
  title: ''
  type: Support
  url: https://support.openspace.ai
- group: learn
  title: ''
  type: Academy
  url: https://learn.openspace.ai
- group: other
  title: ''
  type: Store
  url: https://store.openspace.ai
- group: other
  title: ''
  type: Application
  url: https://app.openspace.ai
- group: build
  title: ''
  type: ProcoreIntegration
  url: https://marketplace.procore.com/apps/openspace
- group: build
  title: ''
  type: AutodeskIntegration
  url: https://construction.autodesk.com/integrations/openspace/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/OpenSpaceAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OpenSpaceAI
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/openspaceai
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/openspace.ai
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://security.openspace.ai/api/mcp
  - status: 200
    url: https://www.openspace.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-23'
description: 'OpenSpace is a visual intelligence platform for the construction industry, headquartered at 333 Kearny Street, San Francisco, California. The company pairs an off-the-shelf 360-degree camera worn on a hardhat with computer-vision software that automatically maps captured imagery to construction floor plans and BIM models, producing a navigable, time-indexed visual record of every jobsite walk. The platform is built around five products: Capture (complete visual record), Field (image-based task management with AI Autolocation), Track (AI-driven progress tracking against schedule), Air (drone imagery management), and BIM+ (3D field tools). OpenSpace reports more than 69 billion square feet captured across projects in 131 countries, with regional presence in Australia, Canada, EU, Japan, Saudi Arabia, Singapore, and the United Kingdom. The company is led by CEO and co-founder Jeevan Kalanithi. OpenSpace integrates with the major construction software stacks, including Procore,
  Autodesk Construction Cloud / Autodesk Build, Revizto, PlanGrid, and Bluebeam. A REST API exists for partner and enterprise integration but is not publicly self-serve; integration access is obtained via OpenSpace''s support and partner channels.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openspace.png
layout: provider
modified: '2026-05-23'
name: OpenSpace
nav: Providers
network: true
overview: 'OpenSpace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Construction Technology, Visual Intelligence, 360 Camera, Jobsite Documentation, and Progress Tracking.


  OpenSpace''s developer surface includes signup flow, documentation, engineering blog, pricing, support, academy / training, YouTube channel, and 23 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 15.1
      score: 16.8
      weight: 0.15
    base: 19.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 19.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openspace/openspace-2026-06-20T191036.png
security:
- kind: domain-security
  name: OpenSpace Domain Security
  slug: openspace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: OpenSpace Trust Center
  slug: openspace-trust-center
  summary_line: SOC 2, GDPR, CSA STAR
slug: openspace
tags:
- Construction Technology
- Visual Intelligence
- 360 Camera
- Jobsite Documentation
- Progress Tracking
- BIM
- Drone Imagery
- Computer Vision
- Artificial Intelligence
- Software-as-a-Service
- San Francisco
- Enterprise
- Construction
- Machine Learning
- Reality Capture
website: https://www.openspace.ai
---
