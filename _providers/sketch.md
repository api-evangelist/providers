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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing Sketch workspaces, members, and documents in the Sketch cloud collaboration platform. Supports Personal Access Token and OAuth 2.0 authentication with scopes for reading and writ
  name: Sketch Cloud API
  slug: sketch-cloud-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/sketch/security/sketch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sketch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sketch/security/sketch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sketch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sketch/security/sketch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sketch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sketch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sketch.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sketch-hq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sketchbv
- group: company
  title: ''
  type: Blog
  url: https://www.sketch.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sketch.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sketch.com/
- group: other
  title: ''
  type: X
  url: https://x.com/sketch
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/sketch/refs/heads/main/plans/sketch-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/sketch/refs/heads/main/rate-limits/sketch-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/sketch/refs/heads/main/finops/sketch-finops.yml
- group: other
  href: https://artifacts.apis.io/sketch/compliance/sketch-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sketch-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sketch-hq/agents
created: '2026-06-13'
description: Sketch is a digital design tool for Mac providing a REST API for managing workspaces, documents, libraries, components, prototypes, and share links in the Sketch cloud collaboration environment. The Cloud REST API (api.sketch.cloud/v1) supports Personal Access Token and OAuth 2.0 authentication, enabling workspace member management, document access, and SCIM provisioning for enterprise identity workflows.
finops:
- has_sources: false
  method: generated
  name: Sketch Finops
  primary_unit: ''
  service_category: ''
  slug: sketch-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sketch.png
layout: provider
modified: '2026-06-13'
name: Sketch
nav: Providers
network: true
overview: 'Sketch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Collaboration, Prototyping, Workspace, and Documents.


  Sketch''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Sketch Plans Pricing
  plan_count: 5
  slug: sketch-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Sketch Rate Limits
  slug: sketch-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 18.4
      score: 18.0
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.35
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sketch/sketch-2026-06-20T194008.png
security:
- kind: domain-security
  name: Sketch Domain Security
  slug: sketch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sketch Vulnerability Disclosure
  slug: sketch-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sketch Trust Center
  slug: sketch-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: sketch
tags:
- Design
- Collaboration
- Prototyping
- Workspace
- Documents
- Library
- Components
website: https://www.sketch.com/
---
