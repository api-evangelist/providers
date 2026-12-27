---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Custosa runtime data‑control plane
  name: Custosa API
  slug: custosa-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://custosa.com/security-policy
- group: auth
  title: ''
  type: Compliance
  url: https://custosa.com/trust.html
- group: design
  href: https://artifacts.apis.io/custosa-com/conformance/custosa-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/custosa-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/custosa-com/llms/custosa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/custosa-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/custosa-com/well-known/custosa-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/custosa-com-security.txt
- group: agent
  href: https://artifacts.apis.io/custosa-com/well-known/custosa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/custosa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/custosa-com/hosts/custosa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/custosa-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://custosa.com/login
- group: auth
  href: https://artifacts.apis.io/custosa-com/security/custosa-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/custosa-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/custosa-com/security/custosa-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/custosa-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/custosa-com/security/custosa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/custosa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://custosa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://custosa.com/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://custosa.com/learn.html
- group: operate
  title: ''
  type: Support
  url: https://custosa.com/contact.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://custosa.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://custosa.com/privacy.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Custosa-Inc
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.custosa.com/openapi.json
  - status: 0
    url: https://api.custosa.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Custosa provides a runtime data‑control plane for enterprise AI, inspecting every record before it reaches the model, redacting by role, and sealing each decision as verifiable evidence. It supports HIPAA‑compliant AI, financial‑services safeguards, and permission‑aware retrieval, helping organisations govern AI data securely and transparently.
image: https://custosa.com/og-default.png
layout: provider
modified: '2026-11-04'
name: Custosa
nav: Providers
network: true
overview: 'Custosa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Governance, Security, Healthcare, and Finance.


  Custosa''s developer surface includes documentation, getting-started guide, support, and 15 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 12.1
      score: 21.1
      weight: 0.15
    base: 23.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.86
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 24.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Custosa Domain Security
  slug: custosa-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Custosa Vulnerability Disclosure
  slug: custosa-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Custosa Trust Center
  slug: custosa-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: custosa-com
tags:
- Artificial Intelligence
- Data Governance
- Security
- Healthcare
- Finance
website: https://custosa.com/
---
