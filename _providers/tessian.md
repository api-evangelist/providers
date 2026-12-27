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
  - '{''url'': ''https://www.tessian.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.proofpoint.com/us/tessian-is-now-proofpoint — a different registrable domain (tessian.com -> proofpoint.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Tessian Agentic Access
  operation_count: 27
  slug: tessian-agentic-access
  summary_line: 27 operations · 10 acting
api_count: 1
apis:
- baseURL: https://your-domain.tessian-platform.com
  baseurl_source: declared
  description: The Beta Endpoints API from Tessian — 1 operation(s) for beta endpoints.
  name: Tessian Beta Endpoints API
  slug: tessian-beta-endpoints-api
- baseURL: https://your-domain.tessian-platform.com
  baseurl_source: declared
  description: The Endpoints API from Tessian — 9 operation(s) for endpoints.
  name: Tessian Endpoints API
  slug: tessian-endpoints-api
artifact_total: 19
collections:
- collection_type: open
  name: Tessian Anomalies API
  slug: open-tessian-anomalies-api
- collection_type: open
  name: Tessian Anomalies Audits API
  slug: open-tessian-audits-api
- collection_type: open
  name: Tessian Anomalies Beta Endpoints API
  slug: open-tessian-beta-endpoints-api
- collection_type: open
  name: Tessian Anomalies Deprecated API
  slug: open-tessian-deprecated-api
- collection_type: open
  name: Tessian Anomalies Endpoints API
  slug: open-tessian-endpoints-api
- collection_type: open
  name: Tessian Anomalies Events API
  slug: open-tessian-events-api
- collection_type: open
  name: Tessian Anomalies Groups API
  slug: open-tessian-groups-api
- collection_type: open
  name: Tessian Anomalies Monitoring API
  slug: open-tessian-monitoring-api
- collection_type: open
  name: Tessian Anomalies Risk API
  slug: open-tessian-risk-api
- collection_type: open
  name: Tessian Anomalies Triggers API
  slug: open-tessian-triggers-api
common:
- group: other
  href: https://artifacts.apis.io/tessian/capabilities/tessian-capability-edges.yml
  title: Tessian Business Capability Map
  type: CapabilityMap
  url: capabilities/tessian-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tessian.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.tessian.com/documentation/api/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.tessian.com/documentation/api/index.html
- group: auth
  href: https://artifacts.apis.io/tessian/authentication/tessian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tessian-authentication.yml
- group: design
  href: https://artifacts.apis.io/tessian/conventions/tessian-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tessian-conventions.yml
- group: design
  href: https://artifacts.apis.io/tessian/errors/tessian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tessian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tessian/conformance/tessian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tessian-conformance.yml
- group: design
  href: https://artifacts.apis.io/tessian/data-model/tessian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tessian-data-model.yml
- group: design
  href: https://artifacts.apis.io/tessian/lifecycle/tessian-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tessian-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tessian/mcp/tessian-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tessian-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tessian/llms/tessian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tessian-llms.txt
- group: other
  href: https://artifacts.apis.io/tessian/overlays/tessian-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tessian-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tessian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tessian/agentic-access/tessian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tessian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tessian/security/tessian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tessian-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tessian
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proofpoint.com/us/legal/api-terms-of-use
- group: operate
  title: ''
  type: Support
  url: mailto:support@tessian.com
- group: company
  title: ''
  type: Website
  url: https://www.tessian.com
created: '2026-07-17'
description: Tessian, now part of Proofpoint, is an AI-powered email security platform that protects against inbound threats (phishing and impersonation), accidental data loss, and deliberate data exfiltration across its Defender, Guardian, Enforcer, Architect, and Constructor modules. The Tessian API is a RESTful, JSON, read-oriented interface that exports security-event, anomaly, company-risk, user-monitoring, audit-log, and trigger data into SIEMs and other data-management tools. It authenticates with a static API token, paginates by checkpoint, and returns ISO 8601 UTC timestamps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tessian.png
layout: provider
modified: '2026-07-21'
name: Tessian
nav: Providers
network: true
overview: 'Tessian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Beta Endpoints API and Endpoints API. Tagged areas include Company, Enterprise, Email Security, Cybersecurity, and Data Loss Prevention.


  The Tessian catalog on APIs.io includes 1 Spectral governance ruleset.


  Tessian''s developer surface includes documentation, API reference, authentication, support, and 16 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Tessian API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: tessian-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.42
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 56.4
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tessian/tessian-2026-09-02T163217.png
security:
- kind: authentication
  name: Tessian Authentication
  slug: tessian-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tessian Domain Security
  slug: tessian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Export Tessian security events to a SIEM
  slug: tessian-export-events-to-siem
  url: https://artifacts.apis.io/tessian/skills/tessian-export-events-to-siem.md
- name: Manage Tessian address/domain groups
  slug: tessian-manage-groups
  url: https://artifacts.apis.io/tessian/skills/tessian-manage-groups.md
- name: Monitor Tessian company risk and anomalies
  slug: tessian-monitor-risk-and-anomalies
  url: https://artifacts.apis.io/tessian/skills/tessian-monitor-risk-and-anomalies.md
slug: tessian
tags:
- Company
- Enterprise
- Email Security
- Cybersecurity
- Data Loss Prevention
- SIEM
- Security
- Phishing
website: https://www.tessian.com
---
