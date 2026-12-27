---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Empirical Security Agentic Access
  operation_count: 9
  slug: empirical-security-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://app.empiricalsecurity.com/api
  baseurl_source: declared
  description: Saved CVE queries and their execution.
  name: Empirical Security CVE Groups API
  slug: empirical-security-cve-groups-api
- baseURL: https://app.empiricalsecurity.com/api
  baseurl_source: declared
  description: Query CVEs using Empirical search syntax.
  name: Empirical Security Search API
  slug: empirical-security-search-api
- baseURL: https://app.empiricalsecurity.com/api
  baseurl_source: declared
  description: Retrieve CVE detail, scores, malware hashes and history.
  name: Empirical Security CV Es API
  slug: empirical-security-cves-api
artifact_total: 18
collections:
- collection_type: open
  name: Empirical Security CVE Groups API
  slug: open-empirical-security-cve-groups-api
- collection_type: open
  name: Empirical Security CVE Groups CVEs API
  slug: open-empirical-security-cves-api
- collection_type: open
  name: Empirical Security CVE Groups Search API
  slug: open-empirical-security-search-api
common:
- group: design
  href: https://artifacts.apis.io/empirical-security/rules/empirical-security-rules.yml
  title: ''
  type: Spectral
  url: rules/empirical-security-rules.yml
- group: design
  href: https://artifacts.apis.io/empirical-security/json-ld/empirical-security-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/empirical-security-context.jsonld
- group: design
  href: https://artifacts.apis.io/empirical-security/vocabulary/empirical-security-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/empirical-security-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/empirical-security/hosts/empirical-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/empirical-security-hosts.yml
- group: build
  href: https://artifacts.apis.io/empirical-security/integrations/empirical-security-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/empirical-security-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/empirical-security/vendors/empirical-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/empirical-security-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://research.empiricalsecurity.com/research?format=rss
- group: other
  href: https://artifacts.apis.io/empirical-security/overlays/empirical-security-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/empirical-security-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.empiricalsecurity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.empiricalsecurity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.empiricalsecurity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.empiricalsecurity.com/api_reference/cves
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.empiricalsecurity.com/authentication
- group: company
  title: ''
  type: Blog
  url: https://research.empiricalsecurity.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.empiricalsecurity.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.empiricalsecurity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.empiricalsecurity.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.empiricalsecurity.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/empirical-security/authentication/empirical-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/empirical-security-authentication.yml
- group: auth
  href: https://artifacts.apis.io/empirical-security/scopes/empirical-security-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/empirical-security-scopes.yml
- group: design
  href: https://artifacts.apis.io/empirical-security/errors/empirical-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/empirical-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/empirical-security/conventions/empirical-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/empirical-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/empirical-security/lifecycle/empirical-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/empirical-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/empirical-security/conformance/empirical-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/empirical-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/empirical-security/data-model/empirical-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/empirical-security-data-model.yml
- group: agent
  href: https://artifacts.apis.io/empirical-security/well-known/empirical-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/empirical-security-well-known.yml
- group: agent
  href: https://artifacts.apis.io/empirical-security/mcp/empirical-security-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/empirical-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/empirical-security/agentic-access/empirical-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/empirical-security-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/empirical-security/security/empirical-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/empirical-security-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/empirical-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/empirical-security/terms/empirical-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/empirical-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/empirical-security/privacy/empirical-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/empirical-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/empirical-security/eligibility/empirical-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/empirical-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/empirical-security/ai-preferences/empirical-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/empirical-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/empirical-security/data-license/empirical-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/empirical-security-data-license.yml
created: '2026-07-17'
description: Empirical Security builds data-driven models that predict which vulnerabilities will actually be exploited, so security teams can prioritize remediation by real-world risk instead of raw CVSS severity. It operates the Foundation (global) model, which combines real-time internet exploitation telemetry with EPSS and monitors 18,000+ exploited CVEs; hourly-updated EPSS models (epss_v3, epss_v4, epss_v5); and Radiant, an organization-specific model that layers your local assets, configurations and internal telemetry on top of the Foundation data. The read-only REST API exposes CVE detail, per-model scores and percentiles, malware hashes, critical indicators, score history, change history, full dataset export, search, and saved CVE groups, secured with OAuth 2.0 client credentials (JWT bearer). Empirical Security is backed by Costanoa Ventures.
image: https://www.empiricalsecurity.com/favicon.ico
json_schemas:
- name: CveGroup
  property_count: 4
  slug: empirical-security-cve-group
- name: Cve
  property_count: 6
  slug: empirical-security-cve
- name: MalwareHash
  property_count: 3
  slug: empirical-security-malware-hash
- name: ScoreHistory
  property_count: 2
  slug: empirical-security-score-history
jsonld:
- class_count: 6
  name: Empirical Security Context
  property_count: 17
  slug: empirical-security-context
layout: provider
modified: '2026-10-06'
name: Empirical Security
nav: Providers
network: true
overview: 'Empirical Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: CVE Groups API, Search API, and CV Es API. Tagged areas include Company, Security, Cybersecurity, Vulnerability Management, and Vulnerability Prioritization.


  The Empirical Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Empirical Security''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 29 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Empirical Security API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: empirical-security-rules
scopes:
- name: Empirical Security Scopes
  scope_count: 1
  slug: empirical-security-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 36.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.25
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 39.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/empirical-security/empirical-security-2026-07-25T213247.png
security:
- kind: authentication
  name: Empirical Security Authentication
  slug: empirical-security-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Empirical Security Domain Security
  slug: empirical-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Monitor a saved CVE group
  slug: empirical-security-monitor-cve-group
  url: https://artifacts.apis.io/empirical-security/skills/empirical-security-monitor-cve-group.md
- name: Prioritize CVEs by exploitation probability
  slug: empirical-security-prioritize-cves
  url: https://artifacts.apis.io/empirical-security/skills/empirical-security-prioritize-cves.md
slug: empirical-security
tags:
- Company
- Security
- Cybersecurity
- Vulnerability Management
- Vulnerability Prioritization
- CVE
- EPSS
- Exploit Prediction
- Threat Intelligence
website: https://www.empiricalsecurity.com
---
