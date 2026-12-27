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
    openapi_examples: false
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Nebulock Agentic Access
  operation_count: 55
  slug: nebulock-agentic-access
  summary_line: 55 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.nebulock.io
  baseurl_source: declared
  description: Actors, users, and hosts — the identity/asset correlation graph.
  name: Nebulock Entities API
  slug: nebulock-entities-api
- baseURL: https://api.nebulock.io
  baseurl_source: declared
  description: Retrieve and manage security findings and their comments.
  name: Nebulock Findings API
  slug: nebulock-findings-api
- baseURL: https://api.nebulock.io
  baseurl_source: declared
  description: Threat hunts, hunt suggestions, and hunt reports.
  name: Nebulock Hunts API
  slug: nebulock-hunts-api
- baseURL: https://api.nebulock.io
  baseurl_source: declared
  description: Create, validate, and run detection rules (Sigma / scheduled SQL).
  name: Nebulock Rules API
  slug: nebulock-rules-api
arazzos:
- description: Create a hunt, add a follow-up directive, then generate and fetch its report.
  name: Run a Nebulock hunt and generate a report
  slug: nebulock-run-hunt-and-report
- description: Validate rule content, create it inactive, then activate it.
  name: Validate and deploy a Nebulock detection rule
  slug: nebulock-validate-and-deploy-rule
artifact_total: 17
collections:
- collection_type: open
  name: Nebulock Public Entities API
  slug: open-nebulock-entities-api
- collection_type: open
  name: Nebulock Public Entities Findings API
  slug: open-nebulock-findings-api
- collection_type: open
  name: Nebulock Public Entities Hunts API
  slug: open-nebulock-hunts-api
- collection_type: open
  name: Nebulock Public Entities Rules API
  slug: open-nebulock-rules-api
common:
- group: other
  href: https://artifacts.apis.io/nebulock/capabilities/nebulock-capability-edges.yml
  title: Nebulock Business Capability Map
  type: CapabilityMap
  url: capabilities/nebulock-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nebulock.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nebulock.io/reference/getting-started-with-the-nebulock-findings-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nebulock.io/docs/access
- group: company
  title: ''
  type: Blog
  url: https://nebulock.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://nebulock.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nebulock
- group: operate
  title: ''
  type: Support
  url: https://docs.nebulock.io/docs/help
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.nebulock.io/
- group: docs
  href: https://artifacts.apis.io/nebulock/openapi/_original/nebulock-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/nebulock-openapi.yml
- group: auth
  href: https://artifacts.apis.io/nebulock/authentication/nebulock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nebulock-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nebulock/agentic-access/nebulock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nebulock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nebulock/security/nebulock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nebulock-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nebulock/mcp/nebulock-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nebulock-mcp.yml
- group: other
  href: https://artifacts.apis.io/nebulock/overlays/nebulock-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nebulock-overlay.yaml
- group: design
  href: https://artifacts.apis.io/nebulock/conformance/nebulock-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nebulock-conformance.yml
- group: design
  href: https://artifacts.apis.io/nebulock/errors/nebulock-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nebulock-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nebulock/lifecycle/nebulock-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nebulock-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nebulock/conventions/nebulock-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nebulock-conventions.yml
- group: design
  href: https://artifacts.apis.io/nebulock/data-model/nebulock-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nebulock-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nebulock/llms/nebulock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nebulock-llms.txt
- group: agent
  href: https://artifacts.apis.io/nebulock/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nebulock/arazzo/nebulock-run-hunt-and-report.yml
  title: Run a Nebulock hunt and generate a report
  type: Arazzo
  url: arazzo/nebulock-run-hunt-and-report.yml
- group: design
  href: https://artifacts.apis.io/nebulock/arazzo/nebulock-validate-and-deploy-rule.yml
  title: Validate and deploy a Nebulock detection rule
  type: Arazzo
  url: arazzo/nebulock-validate-and-deploy-rule.yml
- group: company
  title: ''
  type: Website
  url: https://nebulock.io/
- group: other
  href: https://artifacts.apis.io/nebulock/compliance/nebulock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nebulock-compliance.yml
created: '2026-07-17'
description: Nebulock is an agentic, contextual security-analytics platform built for hunt-first security operations. A swarm of AI agents continuously hunts across cloud, SaaS, network, endpoint, and identity telemetry, maintaining a behavioral Context Graph to surface endpoint- and identity-based threats, close detection coverage gaps, and catch human and agentic insider threats before they escalate into incidents. The platform runs hypothesis-driven investigations, writes and deploys detection rules (Sigma and scheduled SQL), retrohunts historical data, simulates attacks, and maps coverage against MITRE ATT&CK. Nebulock exposes a customer-facing public API for Findings, Entities (actors/users/hosts correlation), Hunts, hunt suggestions and reports, and detection Rules, authenticated with per-organization API keys. The company raised a $25M Series A and is backed by Bain Capital Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nebulock.png
layout: provider
modified: '2026-07-20'
name: Nebulock
nav: Providers
network: true
overview: 'Nebulock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Entities API, Findings API, Hunts API, and 1 more. Tagged areas include Company, Security, Threat Hunting, Threat Detection, and Security Operations.


  The Nebulock catalog on APIs.io includes 1 Spectral governance ruleset.


  Nebulock''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 20 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Nebulock API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: nebulock-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nebulock/nebulock-2026-08-07T184813.png
security:
- kind: authentication
  name: Nebulock Authentication
  slug: nebulock-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Nebulock Domain Security
  slug: nebulock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Author and deploy Nebulock detection rules
  slug: nebulock-manage-detection-rules
  url: https://artifacts.apis.io/nebulock/skills/nebulock-manage-detection-rules.md
- name: Run a threat hunt and generate a report
  slug: nebulock-run-a-hunt
  url: https://artifacts.apis.io/nebulock/skills/nebulock-run-a-hunt.md
- name: Triage Nebulock security findings
  slug: nebulock-triage-findings
  url: https://artifacts.apis.io/nebulock/skills/nebulock-triage-findings.md
slug: nebulock
tags:
- Company
- Security
- Threat Hunting
- Threat Detection
- Security Operations
- Detection Engineering
- AI Agents
- SIEM
website: https://nebulock.io/
---
