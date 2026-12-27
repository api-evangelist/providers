---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: scan.mx Agentic Access
  operation_count: 2
  slug: scan-mx-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Free email deliverability and DNS diagnostics API.
  name: scan.mx API
  slug: scanmx-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/scan-mx/agentic-access/scan-mx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scan-mx-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scan-mx/rules/scan-mx-rules.yml
  title: ''
  type: Spectral
  url: rules/scan-mx-rules.yml
- group: design
  href: https://artifacts.apis.io/scan-mx/json-ld/scan-mx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scan-mx-context.jsonld
- group: design
  href: https://artifacts.apis.io/scan-mx/vocabulary/scan-mx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scan-mx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scan-mx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scan-mx/data-model/scan-mx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scan-mx-data-model.yml
- group: auth
  href: https://artifacts.apis.io/scan-mx/security/scan-mx-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scan-mx-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/scan-mx/errors/scan-mx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scan-mx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scan-mx/conformance/scan-mx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scan-mx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scan-mx/llms/scan-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scan-mx-llms.txt
- group: auth
  href: https://artifacts.apis.io/scan-mx/well-known/scan-mx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scan-mx-security.txt
- group: auth
  href: https://artifacts.apis.io/scan-mx/well-known/scan-mx-a-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scan-mx-a-security.txt
- group: agent
  href: https://artifacts.apis.io/scan-mx/well-known/scan-mx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scan-mx-well-known.yml
- group: other
  href: https://artifacts.apis.io/scan-mx/hosts/scan-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scan-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/scan-mx/vendors/scan-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scan-mx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scan.mx/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scan.mx/privacy
- group: auth
  href: https://artifacts.apis.io/scan-mx/security/scan-mx-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scan-mx-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scan-mx/security/scan-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scan-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scan.mx/
created: '2026-11-23'
description: scan.mx provides a free SPF, DKIM and DMARC checking service for email authentication. It offers API and MCP endpoints to diagnose email and DNS configurations, grade domain email setups, and generate public permalinks for reports. The service runs in the Netherlands with data stored in the EU, emphasizing privacy and European defaults. No signup is required, and users can opt‑out of scanning.
image: https://scan.mx/og.png
json_schemas:
- name: Report
  property_count: 11
  slug: scan-mx-report
jsonld:
- class_count: 2
  name: Scan Mx Context
  property_count: 18
  slug: scan-mx-context
layout: provider
modified: '2026-11-23'
name: scan.mx
nav: Providers
network: true
overview: 'scan.mx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Authentication, Security, DNS, and Free.


  The scan.mx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: scan.mx API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: scan-mx-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 22.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.8
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 21.3
    developer_ergonomics: 6.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: scan.mx Domain Security
  slug: scan-mx-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: scan.mx Vulnerability Disclosure
  slug: scan-mx-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scan-mx
tags:
- Email
- Authentication
- Security
- DNS
- Free
website: https://scan.mx/
---
