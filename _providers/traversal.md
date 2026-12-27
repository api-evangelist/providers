---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.traversal.com
  baseurl_source: declared
  description: Create, list, retrieve, and continue investigation sessions.
  name: Traversal Sessions API
  slug: traversal-sessions-api
artifact_total: 9
collections:
- collection_type: open
  name: Traversal Sessions API
  slug: open-traversal-sessions-api
common:
- group: other
  href: https://artifacts.apis.io/traversal/capabilities/traversal-capability-edges.yml
  title: Traversal Business Capability Map
  type: CapabilityMap
  url: capabilities/traversal-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.traversal.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.traversal.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.traversal.com/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.traversal.com/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.traversal.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@traversal.com
- group: start
  title: ''
  type: SignUp
  url: https://app.traversal.com/login
- group: docs
  href: https://artifacts.apis.io/traversal/openapi/_original/traversal-sessions-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/traversal-sessions-openapi.yaml
- group: other
  href: https://artifacts.apis.io/traversal/overlays/traversal-sessions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/traversal-sessions-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/traversal/mcp/traversal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/traversal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/traversal/llms/traversal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traversal-llms.txt
- group: agent
  href: https://artifacts.apis.io/traversal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traversal/conventions/traversal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/traversal-conventions.yml
- group: design
  href: https://artifacts.apis.io/traversal/conventions/traversal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/traversal-conventions.yml
- group: design
  href: https://artifacts.apis.io/traversal/errors/traversal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traversal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traversal/lifecycle/traversal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/traversal-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/traversal/changelog/traversal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/traversal-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.traversal.com
- group: design
  href: https://artifacts.apis.io/traversal/conformance/traversal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traversal-conformance.yml
- group: auth
  href: https://artifacts.apis.io/traversal/security/traversal-trust-center.yml
  title: ''
  type: Compliance
  url: security/traversal-trust-center.yml
- group: design
  href: https://artifacts.apis.io/traversal/data-model/traversal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traversal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/traversal/authentication/traversal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traversal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traversal/security/traversal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/traversal-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/traversal/security/traversal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/traversal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traversal/security/traversal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/traversal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/traversal/security/traversal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traversal-domain-security.yml
created: '2026-07-17'
description: Traversal is an AI SRE (Site Reliability Engineering) platform that autonomously triages alerts, performs root-cause analysis, and helps prevent production incidents across an enterprise's entire observability stack. Founded in 2023 by AI researchers from MIT, Columbia, Berkeley, and Cornell and based in New York City, Traversal created the "AI SRE" category using causal machine learning and agentic AI. Its V1 Sessions API and hosted MCP server let teams launch investigations programmatically and from AI clients (Claude, Cursor, and others). Backed by Sequoia and Kleiner Perkins (~$53M raised).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/traversal.png
layout: provider
mcp_servers:
- description: Traversal operates an official hosted (remote) MCP server that lets any streamable-http MCP client — Claude Code, Claude Desktop, Cursor, OpenCode, ChatGPT, Windsurf, VS Code — run investigations agai
  name: Traversal
  slug: traversal
modified: '2026-07-21'
name: Traversal
nav: Providers
network: true
overview: 'Traversal publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Sessions API. Tagged areas include Company, Artificial Intelligence, AI SRE, Site Reliability Engineering, and Observability.


  The Traversal catalog on APIs.io includes 1 Spectral governance ruleset.


  Traversal''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, changelog, and 20 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Traversal API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: traversal-rules
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.97
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 43.0
  provenance:
    conformance: derived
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
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/traversal/traversal-2026-08-17T082630.png
security:
- kind: authentication
  name: Traversal Authentication
  slug: traversal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Traversal Domain Security
  slug: traversal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Traversal Vulnerability Disclosure
  slug: traversal-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Traversal Trust Center
  slug: traversal-trust-center
  summary_line: SOC 2 Type II, GDPR, HIPAA
skill_count: 1
skills:
- name: traversal-investigate-incident
  slug: traversal-investigate-incident
  url: https://artifacts.apis.io/traversal/skills/traversal-investigate-incident.md
slug: traversal
tags:
- Company
- Artificial Intelligence
- AI SRE
- Site Reliability Engineering
- Observability
- Incident Management
- Root Cause Analysis
- DevOps
- MCP
website: https://www.traversal.com
---
