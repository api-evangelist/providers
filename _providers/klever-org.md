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
  - authentication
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
    cli: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Klever provides a REST API for blockchain data and transaction operations on the mainnet.
  name: Klever API
  slug: klever-api
- baseURL: https://multisign.mainnet.klever.org
  baseurl_source: declared
  description: 'klever-org API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: klever-org API
  slug: klever-org-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/klever-org/capabilities/klever-org-capability-edges.yml
  title: klever-org Business Capability Map
  type: CapabilityMap
  url: capabilities/klever-org-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/klever-org/rules/klever-org-rules.yml
  title: ''
  type: Spectral
  url: rules/klever-org-rules.yml
- group: design
  href: https://artifacts.apis.io/klever-org/json-ld/klever-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/klever-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/klever-org/vocabulary/klever-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/klever-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/klever-org/data-model/klever-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/klever-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/klever-org/conformance/klever-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/klever-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/klever-org/llms/klever-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klever-org-llms.txt
- group: other
  href: https://artifacts.apis.io/klever-org/hosts/klever-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/klever-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/klever-org/vendors/klever-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/klever-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/klever-org/packages/klever-org-packages.yml
  title: ''
  type: SDKs
  url: packages/klever-org-packages.yml
- group: build
  href: https://artifacts.apis.io/klever-org/packages/klever-org-packages.yml
  title: ''
  type: Packages
  url: packages/klever-org-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/discourse/discourse-mcp#quick-start-release
- group: auth
  href: https://artifacts.apis.io/klever-org/security/klever-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klever-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klever.org/
- group: company
  title: ''
  type: Blog
  url: https://klever.org/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.klever.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klever.org/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://klever.org/terms-of-use/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.klever.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.klever.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.klever.org/
- group: commercial
  href: https://artifacts.apis.io/klever-org/terms/klever-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/klever-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/klever-org/privacy/klever-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klever-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klever-org/eligibility/klever-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/klever-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/klever-org/ai-preferences/klever-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/klever-org-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/klever-org/data-license/klever-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/klever-org-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Public documentation references a REST API at https://api.mainnet.klever.org/v1.0/ but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://forum.klever.org/c/kleverchain/developers/9
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Klever is a blockchain platform offering a high-performance virtual machine (KVM) for building lightning-fast decentralized applications. It provides staking, validator services, and developer tools, aiming to simplify smart contract execution with efficiency, security, and intuitiveness. The ecosystem includes a comprehensive documentation portal, community blog, and support desk.
image: https://klever.org/wp-content/uploads/2024/09/Primary.png
json_schemas:
- name: PostTransactionRequest
  property_count: 5
  slug: klever-org-post-transaction-request
jsonld:
- class_count: 1
  name: Klever Org Context
  property_count: 5
  slug: klever-org-context
layout: provider
modified: '2026-10-30'
name: klever-org
nav: Providers
network: true
overview: 'klever-org is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Cryptocurrency, Smart Contracts, and Developer Platform.


  The klever-org catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  klever-org''s developer surface includes getting-started guide, engineering blog, support, documentation, API reference, and 21 more developer resources.'
random_paper: 22
rate_limits:
- limit_count: 0
  name: klever-org Rate Limits
  slug: klever-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: klever-org API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: klever-org-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.26
  coverage:
    artifact_dirs: 36
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klever-org/klever-org-2026-11-03T134441.png
security:
- kind: authentication
  name: klever-org Authentication
  slug: klever-org-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: klever-org Domain Security
  slug: klever-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: klever-org
tags:
- Company
- Blockchain
- Cryptocurrency
- Smart Contracts
- Developer Platform
website: https://klever.org/
---
