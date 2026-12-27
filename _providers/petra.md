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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to Petra Security data and functionality.
  name: Petra Security API
  slug: petra-security-api
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/petra/changelog/petra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/petra-changelog.yml
- group: auth
  href: https://artifacts.apis.io/petra/authentication/petra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/petra-authentication.yml
- group: design
  href: https://artifacts.apis.io/petra/conformance/petra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/petra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/petra/llms/petra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/petra-llms.txt
- group: other
  href: https://artifacts.apis.io/petra/a2a/petra-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/petra-a2a.yml
- group: other
  href: https://artifacts.apis.io/petra/hosts/petra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/petra-hosts.yml
- group: other
  href: https://artifacts.apis.io/petra/vendors/petra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/petra-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.petrasecurity.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.petrasecurity.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.petrasecurity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.petrasecurity.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/petra/security/petra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.petrasecurity.com
- group: other
  href: https://artifacts.apis.io/petra/privacy/petra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/petra-privacy-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.petrasecurity.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.petrasecurity.com/.well-known/skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://support.petrasecurity.com/mcp
  - status: 200
    url: https://www.petrasecurity.com
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Petra Security provides modern ITDR (Identity Threat Detection and Response) solutions, helping organizations detect, investigate, and remediate security incidents across email, documents, and user accounts. Their platform offers real‑time alerts, automated response playbooks, and detailed forensic data, catering to MSPs, resellers, and internal security teams. Founded with backing from Lemnos Labs, Petra aims to simplify complex security operations and improve overall threat visibility for enterprises.
image: https://www.petrasecurity.com/opengraph-image?c5d151ee11ca9e2c
layout: provider
modified: '2026-10-12'
name: Petra
nav: Providers
network: true
overview: 'Petra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Security API. Tagged areas include Company, Security, ITDR, Software-as-a-Service, and Threat Detection.


  The Petra catalog on APIs.io includes 1 Spectral governance ruleset.


  Petra''s developer surface includes changelog, authentication, support, documentation, API reference, and 11 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Petra API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: petra-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 34.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 38.8
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 34.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/petra/petra-2026-11-03T141141.png
security:
- kind: authentication
  name: Petra Authentication
  slug: petra-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Petra Domain Security
  slug: petra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: petra
tags:
- Company
- Security
- ITDR
- Software-as-a-Service
- Threat Detection
website: https://www.petrasecurity.com
---
