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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SukukFi provides a decentralized credit marketplace API documented at https://docs.sukuk.fi. The docs describe endpoints for product status, live pools, vaults, deposits, and redemption, but no machin
  name: SukukFi API
  slug: sukukfi-api
- description: 'SukukFi API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SukukFi API
  slug: sukuk-fi-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/sukuk-fi/rules/sukuk-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/sukuk-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/sukuk-fi/vocabulary/sukuk-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sukuk-fi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sukuk-fi/conformance/sukuk-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sukuk-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sukuk-fi/llms/sukuk-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sukuk-fi-llms.txt
- group: other
  href: https://artifacts.apis.io/sukuk-fi/hosts/sukuk-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sukuk-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/sukuk-fi/vendors/sukuk-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sukuk-fi-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sukukfi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sukuk.fi/getting-started
- group: auth
  href: https://artifacts.apis.io/sukuk-fi/security/sukuk-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sukuk-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sukuk.fi/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sukuk.fi/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sukuk.fi/
- group: company
  title: ''
  type: Blog
  url: https://blog.sukuk.fi/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.sukuk.fi/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.sukuk.fi/terms-of-use
coverage:
  checked: '2026-11-25'
  detail: Docs are public HTML but no OpenAPI/AsyncAPI/GraphQL spec is published.
  evidence:
  - status: 404
    url: https://docs.sukuk.fi/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SukukFi is a decentralized credit marketplace built on the Berachain blockchain, connecting stablecoin capital to telecom invoice financing. It offers profit‑yielding, Sharia‑compliant instruments backed by Tier‑1 telecom operations, allowing investors to earn returns while telecom companies obtain working capital. The platform emphasizes transparency, security audits, and compliance with Islamic finance principles.
layout: provider
modified: '2026-11-25'
name: SukukFi
nav: Providers
network: true
overview: 'SukukFi is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Blockchain, Islamic Finance, Telecommunications, and Credit Marketplace.


  The SukukFi catalog on APIs.io includes 1 Spectral governance ruleset.


  SukukFi''s developer surface includes getting-started guide, documentation, engineering blog, and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: SukukFi API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: sukuk-fi-rules
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.36
      facet: regulatory
      mean: 20.4
      score: 11.3
      weight: 0.15
    base: 21.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.56
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 32.6
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 20.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SukukFi Domain Security
  slug: sukuk-fi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sukuk-fi
tags:
- Finance
- Blockchain
- Islamic Finance
- Telecommunications
- Credit Marketplace
website: https://sukuk.fi/
---
