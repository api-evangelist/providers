---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: BlueVeta Upright Agentic Access
  operation_count: 1
  slug: blueveta-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://blueveta.com/api/upright
  baseurl_source: declared
  description: 'Product photo rotation detection API: send image bytes or a public image URL and get the 4-axis rotation (0/90/180/270 degrees) and fine-tilt angle with calibrated confidence, optionally with the corr'
  name: Upright Detection API
  slug: upright-detection-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/blueveta/capabilities/blueveta-capability-edges.yml
  title: BlueVeta Upright Business Capability Map
  type: CapabilityMap
  url: capabilities/blueveta-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blueveta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blueveta/conventions/blueveta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blueveta-conventions.yml
- group: agent
  href: https://artifacts.apis.io/blueveta/agentic-access/blueveta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blueveta-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/blueveta/rules/blueveta-rules.yml
  title: ''
  type: Spectral
  url: rules/blueveta-rules.yml
- group: design
  href: https://artifacts.apis.io/blueveta/json-ld/blueveta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blueveta-context.jsonld
- group: design
  href: https://artifacts.apis.io/blueveta/vocabulary/blueveta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blueveta-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blueveta/data-model/blueveta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blueveta-data-model.yml
- group: design
  href: https://artifacts.apis.io/blueveta/errors/blueveta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blueveta-problem-types.yml
- group: build
  href: https://artifacts.apis.io/blueveta/mcp/blueveta-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/blueveta-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/blueveta/mcp/blueveta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blueveta-mcp.yml
- group: build
  href: https://artifacts.apis.io/blueveta/packages/blueveta-packages.yml
  title: ''
  type: SDKs
  url: packages/blueveta-packages.yml
- group: build
  href: https://artifacts.apis.io/blueveta/packages/blueveta-packages.yml
  title: ''
  type: Packages
  url: packages/blueveta-packages.yml
- group: auth
  href: https://artifacts.apis.io/blueveta/authentication/blueveta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blueveta-authentication.yml
- group: design
  href: https://artifacts.apis.io/blueveta/conformance/blueveta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blueveta-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/blueveta/plans/blueveta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blueveta-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blueveta/llms/blueveta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blueveta-llms.txt
- group: other
  href: https://artifacts.apis.io/blueveta/hosts/blueveta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blueveta-hosts.yml
- group: other
  href: https://artifacts.apis.io/blueveta/vendors/blueveta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blueveta-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blueveta.com/terms
- group: auth
  title: ''
  type: Security
  url: https://blueveta.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blueveta.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://blueveta.com/upright
- group: start
  title: ''
  type: Login
  url: https://blueveta.com/sign-in
- group: auth
  href: https://artifacts.apis.io/blueveta/security/blueveta-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blueveta-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blueveta/security/blueveta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blueveta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blueveta/security/blueveta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blueveta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blueveta.com/upright
- group: docs
  title: ''
  type: Documentation
  url: https://blueveta.com/upright
- group: docs
  title: ''
  type: APIReference
  url: https://blueveta.com/upright
- group: operate
  title: ''
  type: Support
  url: https://blueveta.com/contact
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Tomerbarm/blueveta-upright-mcp
created: '2026-11-25'
description: BlueVeta Upright (BlueVetaUpright) is a standalone product-photo rotation-detection API from BlueVeta, separate from its pack-generation platform. Send a product photo as raw bytes or a public URL and it reports whether the photo is sideways or upside-down, the 4-axis and fine-tilt rotation with calibrated confidence, and optionally returns the corrected image. It is priced per credit with no subscription, uses bearer API keys with live and test modes, and ships an npm MCP server (blueveta-upright-mcp) exposing a detect_rotation tool for MCP-compatible agents.
image: https://blueveta.com/og/og-home-collage.jpg
json_schemas:
- name: DetectResponse
  property_count: 14
  slug: blueveta-detect-response
jsonld:
- class_count: 1
  name: Blueveta Context
  property_count: 14
  slug: blueveta-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 1 tool listed.
  name: BlueVetaUpright MCP server
  slug: bluevetaupright-mcp-server
modified: '2026-12-07'
name: BlueVeta Upright
nav: Providers
network: true
overview: 'BlueVeta Upright publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Upright Detection API. Tagged areas include Company, Photos, Orientation, Artificial Intelligence, and Image Processing.


  The BlueVeta Upright catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BlueVeta Upright''s developer surface includes authentication, pricing, documentation, API reference, support, and 27 more developer resources.'
plans:
- name: BlueVeta Upright Plans Pricing
  plan_count: 3
  slug: blueveta-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: BlueVeta Upright API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: blueveta-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 61.9
    developer_ergonomics: 41.3
    discoverability: 71.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BlueVeta Upright Authentication
  slug: blueveta-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: BlueVeta Upright Domain Security
  slug: blueveta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BlueVeta Upright Vulnerability Disclosure
  slug: blueveta-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: BlueVeta Upright Trust Center
  slug: blueveta-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: detect-photo-rotation
  slug: blueveta-detect-photo-rotation
  url: https://artifacts.apis.io/blueveta/skills/blueveta-detect-photo-rotation.md
slug: blueveta
tags:
- Company
- Photos
- Orientation
- Artificial Intelligence
- Image Processing
- MCP
- Computer Vision
website: https://blueveta.com/upright
---
