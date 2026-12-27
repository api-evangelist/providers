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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.oneleet.com
  baseurl_source: declared
  description: Novoflow API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Novoflow API
  slug: novoflow-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/novoflow/rules/novoflow-rules.yml
  title: ''
  type: Spectral
  url: rules/novoflow-rules.yml
- group: design
  href: https://artifacts.apis.io/novoflow/vocabulary/novoflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novoflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/novoflow/conformance/novoflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novoflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novoflow/llms/novoflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novoflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/novoflow/well-known/novoflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novoflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/novoflow/hosts/novoflow-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/novoflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/novoflow/vendors/novoflow-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/novoflow-vendors.yml
- group: build
  href: https://artifacts.apis.io/novoflow/packages/novoflow-packages.yml
  title: ''
  type: SDKs
  url: packages/novoflow-packages.yml
- group: build
  href: https://artifacts.apis.io/novoflow/packages/novoflow-packages.yml
  title: ''
  type: Packages
  url: packages/novoflow-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.oneleet.com/articles/6680711870-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oneleet.com/
- group: auth
  href: https://artifacts.apis.io/novoflow/security/novoflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novoflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.novoflow.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.oneleet.com/novoflow
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.novoflow.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.novoflow.io/terms-of-service
- group: company
  title: ''
  type: Newsroom
  url: https://www.novoflow.io/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.novoflow.io/contact
- group: start
  title: ''
  type: Login
  url: https://dashboard.novoflow.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novoflow
coverage:
  checked: '2026-12-25'
  detail: Novoflow sells computer-using AI agents that drive a medical practice's EHR by reading the screen, clicking and typing (onboarding is "create one staff login for the agent"); it publishes no developer portal, no API reference, and no machine-readable contract. api.novoflow.io does not resolve, and /developers, /docs, /api and /developer on the marketing site all return 404. The MCP endpoint at api.oneleet.com/mcp belongs to Oneleet, a third-party trust-center vendor whose product is linked from trust.oneleet.com/novoflow; it is not Novoflow's.
  evidence:
  - status: 200
    url: https://www.novoflow.io/
  - status: 404
    url: https://www.novoflow.io/developers
  - status: 404
    url: https://www.novoflow.io/docs
  - status: 404
    url: https://www.novoflow.io/api
  - status: 404
    url: https://www.novoflow.io/developer
  - status: 0
    url: https://api.novoflow.io/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Novoflow builds computer-using AI agents that operate inside a medical practice's electronic health record (EHR) the same way staff do -- reading the screen, clicking, typing, and navigating -- to automate scheduling, claims, clinical notes, and other operational workflows without requiring the practice to change its underlying software. The company is HIPAA compliant, SOC 2 Type II compliant, and backed by Y Combinator.
image: https://www.novoflow.io/og-image.png
layout: provider
modified: '2026-12-25'
name: Novoflow
nav: Providers
network: true
overview: 'Novoflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, AI Agents, Computer Use, EHR Automation, and Medical Practice Operations.


  The Novoflow catalog on APIs.io includes 1 Spectral governance ruleset.


  Novoflow''s developer surface includes getting-started guide, documentation, support, and 17 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Novoflow API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: novoflow-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    base: 27.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Novoflow Domain Security
  slug: novoflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: novoflow
tags:
- Healthcare
- AI Agents
- Computer Use
- EHR Automation
- Medical Practice Operations
- HIPAA
- SOC 2
website: https://www.novoflow.io/
---
