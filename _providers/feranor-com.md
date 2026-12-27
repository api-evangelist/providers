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
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Feranor Agentic Access
  operation_count: 13
  slug: feranor-com-agentic-access
  summary_line: 13 operations · 5 acting
api_count: 1
apis:
- baseURL: http://localhost
  baseurl_source: declared
  description: Version, operations and logs, for the console and the administrator.
  name: Feranor Administration API
  slug: feranor-com-administration-api
- baseURL: http://localhost
  baseurl_source: declared
  description: Probes for systemd, Docker and Kubernetes.
  name: Feranor Health API
  slug: feranor-com-health-api
- baseURL: http://localhost
  baseurl_source: declared
  description: The public half of the key store, for senders and verifiers.
  name: Feranor Keys API
  slug: feranor-com-keys-api
- baseURL: http://localhost
  baseurl_source: declared
  description: 'Encryption, decryption, signature, verification and inspection: each is recorded in the audit journal when one is configured.'
  name: Feranor Operations API
  slug: feranor-com-operations-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/feranor-com/capabilities/feranor-com-capability-edges.yml
  title: Feranor Business Capability Map
  type: CapabilityMap
  url: capabilities/feranor-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/feranor-com/agentic-access/feranor-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/feranor-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/feranor-com/rules/feranor-com-rules.yml
  title: ''
  type: Spectral
  url: rules/feranor-com-rules.yml
- group: design
  href: https://artifacts.apis.io/feranor-com/json-ld/feranor-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feranor-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/feranor-com/vocabulary/feranor-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feranor-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/feranor-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/feranor-com/data-model/feranor-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feranor-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.feranor.com/pqc/advisories
- group: design
  href: https://artifacts.apis.io/feranor-com/errors/feranor-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feranor-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feranor-com/conformance/feranor-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feranor-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feranor-com/llms/feranor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feranor-com-llms.txt
- group: other
  href: https://artifacts.apis.io/feranor-com/a2a/feranor-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/feranor-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/feranor-com/well-known/feranor-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feranor-com-security.txt
- group: auth
  href: https://artifacts.apis.io/feranor-com/well-known/feranor-com-feranor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/feranor-com-feranor-security.txt
- group: agent
  href: https://artifacts.apis.io/feranor-com/well-known/feranor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feranor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/feranor-com/hosts/feranor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feranor-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.feranor.com/terms
- group: docs
  title: ''
  type: APIReference
  url: https://www.feranor.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/feranor-com/authentication/feranor-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feranor-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/feranor-com/security/feranor-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/feranor-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/feranor-com/security/feranor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feranor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.feranor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.feranor.com/pqc
- group: docs
  title: ''
  type: Documentation
  url: https://www.feranor.com/pqc/architecture
- group: docs
  title: ''
  type: Documentation
  url: https://www.feranor.com/pqc/releases
- group: docs
  title: ''
  type: Documentation
  url: https://www.feranor.com/pqc/advisories
- group: company
  title: ''
  type: Blog
  url: https://www.feranor.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.feranor.com/dhg
- group: docs
  title: ''
  type: Documentation
  url: https://www.feranor.com/check
- group: docs
  title: ''
  type: Documentation
  url: https://www.feranor.com/referral
created: '2026-11-07'
description: Feranor is a French publisher of the Feranor PQC Suite, offering post‑quantum encryption and signature solutions. They provide consulting on distributed systems and AI agent architecture, employing the DHG method. Their services include secure key management, compliance guidance, and a partner program for integrators.
image: https://www.feranor.com/assets/img/og-pqc.png
json_schemas:
- name: HealthStatus
  property_count: 0
  slug: feranor-com-health-status
- name: InspectionReport
  property_count: 11
  slug: feranor-com-inspection-report
- name: LogsReport
  property_count: 2
  slug: feranor-com-logs-report
- name: OperationsReport
  property_count: 2
  slug: feranor-com-operations-report
- name: VersionReport
  property_count: 6
  slug: feranor-com-version-report
jsonld:
- class_count: 15
  name: Feranor Com Context
  property_count: 66
  slug: feranor-com-context
layout: provider
modified: '2026-11-07'
name: Feranor
nav: Providers
network: true
overview: 'Feranor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Administration API, Health API, Keys API, and 1 more. Tagged areas include Security, Encryption, Post-Quantum, Consulting, and Artificial Intelligence.


  The Feranor catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Feranor''s developer surface includes API reference, authentication, documentation, engineering blog, and 26 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Feranor API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 6
    warn: 1
  slug: feranor-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Feranor Authentication
  slug: feranor-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Feranor Domain Security
  slug: feranor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Feranor Vulnerability Disclosure
  slug: feranor-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: feranor-com-sign-verify
  slug: feranor-com-sign-verify
  url: https://artifacts.apis.io/feranor-com/skills/feranor-com-sign-verify.md
slug: feranor-com
tags:
- Security
- Encryption
- Post-Quantum
- Consulting
- Artificial Intelligence
website: https://www.feranor.com/
---
