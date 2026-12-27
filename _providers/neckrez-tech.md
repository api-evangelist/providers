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
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: Neckrez Agentic Access
  operation_count: 15
  slug: neckrez-tech-agentic-access
  summary_line: 15 operations · 10 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://neckrez.tech
  baseurl_source: declared
  description: Plans, locations and operating systems (open)
  name: Neckrez Catalogue API
  slug: neckrez-tech-catalogue-api
- baseURL: https://neckrez.tech
  baseurl_source: declared
  description: Servers, backups and balance
  name: Neckrez Public API
  slug: neckrez-tech-public-api-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/neckrez-tech/capabilities/neckrez-tech-capability-edges.yml
  title: Neckrez Business Capability Map
  type: CapabilityMap
  url: capabilities/neckrez-tech-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/neckrez-tech/agentic-access/neckrez-tech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neckrez-tech-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/neckrez-tech/rules/neckrez-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/neckrez-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/neckrez-tech/json-ld/neckrez-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neckrez-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/neckrez-tech/vocabulary/neckrez-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neckrez-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neckrez-tech/data-model/neckrez-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neckrez-tech-data-model.yml
- group: auth
  href: https://artifacts.apis.io/neckrez-tech/security/neckrez-tech-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/neckrez-tech-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/neckrez-tech/errors/neckrez-tech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neckrez-tech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neckrez-tech/conformance/neckrez-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neckrez-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neckrez-tech/llms/neckrez-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neckrez-tech-llms.txt
- group: other
  href: https://artifacts.apis.io/neckrez-tech/hosts/neckrez-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neckrez-tech-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://neckrez.tech/llms.txt
- group: auth
  href: https://artifacts.apis.io/neckrez-tech/authentication/neckrez-tech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neckrez-tech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/neckrez-tech/security/neckrez-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neckrez-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neckrez-tech/security/neckrez-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neckrez-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neckrez.tech
- group: docs
  title: ''
  type: Documentation
  url: https://neckrez.tech/docs
- group: operate
  title: ''
  type: Support
  url: https://neckrez.tech/support
- group: company
  title: ''
  type: Blog
  url: https://neckrez.tech/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neckrez.tech/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neckrez.tech/legal/privacy
created: '2026-11-23'
description: Neckrez provides on-demand virtual private servers (VPS), dedicated CPU, GPU, and bare metal machines with instant provisioning and cryptocurrency payment options. Customers can spin up a server in minutes, paying hourly rates without KYC requirements. The platform emphasizes privacy, flexible billing, and a wide range of operating system choices, targeting developers, bots, VPN services, and high‑performance workloads.
image: https://neckrez.tech/og-image.png
json_schemas:
- name: BackupIn
  property_count: 2
  slug: neckrez-tech-backup-in
- name: Backup
  property_count: 8
  slug: neckrez-tech-backup
- name: BulkDeployIn
  property_count: 3
  slug: neckrez-tech-bulk-deploy-in
- name: DeployIn
  property_count: 14
  slug: neckrez-tech-deploy-in
- name: Server
  property_count: 12
  slug: neckrez-tech-server
- name: Transaction
  property_count: 8
  slug: neckrez-tech-transaction
jsonld:
- class_count: 7
  name: Neckrez Tech Context
  property_count: 36
  slug: neckrez-tech-context
layout: provider
modified: '2026-11-23'
name: Neckrez
nav: Providers
network: true
overview: 'Neckrez publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catalogue API and Public API. Tagged areas include Hosting, VPS, Crypto Payments, and Cloud.


  The Neckrez catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Neckrez''s developer surface includes API reference, authentication, documentation, support, engineering blog, and 16 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Neckrez API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 5
  slug: neckrez-tech-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 19.5
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 72.5
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Neckrez Authentication
  slug: neckrez-tech-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Neckrez Domain Security
  slug: neckrez-tech-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Neckrez Vulnerability Disclosure
  slug: neckrez-tech-vulnerability-disclosure
  summary_line: no policy recorded
slug: neckrez-tech
tags:
- Hosting
- VPS
- Crypto Payments
- Cloud
website: https://neckrez.tech
---
