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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/togal-ai/security/togal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/togal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.togal.ai
- group: other
  title: ''
  type: HowItWorks
  url: https://www.togal.ai/how-it-works
- group: other
  title: ''
  type: Features
  url: https://www.togal.ai/features
- group: commercial
  title: ''
  type: Pricing
  url: https://www.togal.ai/pricing
- group: company
  title: ''
  type: About
  url: https://www.togal.ai/about
- group: start
  title: ''
  type: Demo
  url: https://www.togal.ai/demo
- group: start
  title: ''
  type: Login
  url: https://www-prod.togal.ai/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.togal.ai/blog
- group: other
  title: ''
  type: CaseStudies
  url: https://www.togal.ai/case-study/coastal-construction-case-study
- group: operate
  title: ''
  type: FAQ
  url: https://www.togal.ai/faq
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.togal.ai
- group: build
  title: ''
  type: Integrations
  url: https://help.togal.ai/integrations
- group: operate
  title: ''
  type: Support
  url: https://www.togal.ai/support
- group: company
  title: ''
  type: Careers
  url: https://www.togal.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.togal.ai/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Togal-ai-Team
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/togal-ai
created: '2026-05-24'
description: Togal.AI is a Miami, Florida construction-technology company building AI-powered takeoff and estimating software for the architecture, engineering, and construction (AEC) industry. Founded by former U.S. Congressman Patrick Murphy out of his family's multi-generational construction business, the cloud-based platform applies computer-vision and deep-learning models to architectural drawings and blueprints to automatically detect, measure, count, label, and compare project spaces and features — reporting up to 98% accuracy against AIA measurement standards and reducing manual estimating effort by roughly 80%. Signature capabilities include the Togal Button (one-click automated takeoff), AI-powered image, text, and pattern search across plan sets, drawing-set comparison for change quantification, real- time multi-user cloud collaboration, and Togal.CHAT, a natural-language assistant that lets estimators query plans, verify quantities, identify errors, and draft RFPs. The product
  serves drywall, electrical, mechanical, plumbing, glazing, landscaping, painting, FF&E, and general-contracting trades, with documented case studies (e.g., Coastal Construction) showing multi-hour-per-plan-set savings and seven-figure annual ROI. Togal.AI's revenue model is SaaS subscriptions sold to estimators, subcontractors, and general contractors; there is no public developer API, SDK, or open-source release, and the only known third-party integration is Service Titan plus data export to Excel and downstream estimating tools.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/togal-ai.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.togal.ai over HTTP.
  name: Togal.AI MCP Server
  slug: togal-ai
modified: '2026-05-24'
name: Togal.AI
nav: Providers
network: true
overview: 'Togal.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Construction Technology, AEC, Estimating, and Takeoff.


  Togal.AI''s developer surface includes pricing, engineering blog, FAQ, support, GitHub presence, and 13 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  previous_composite: 9.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/togal-ai/togal-ai-2026-06-20T195432.png
security:
- kind: domain-security
  name: Togal.AI Domain Security
  slug: togal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: togal-ai
tags:
- Construction
- Construction Technology
- AEC
- Estimating
- Takeoff
- Blueprints
- Computer Vision
- Deep Learning
- Document AI
- Drawing Analysis
- Software-as-a-Service
- Miami
website: https://www.togal.ai
---
