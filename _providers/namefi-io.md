---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Namefi Agentic Access
  operation_count: 71
  slug: namefi-io-agentic-access
  summary_line: 71 operations · 32 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The admin API from Namefi — 3 operation(s) for admin.
  name: Namefi Admin API
  slug: namefi-io-admin-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The auth API from Namefi — 10 operation(s) for auth.
  name: Namefi Auth API
  slug: namefi-io-auth-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The balance API from Namefi — 3 operation(s) for balance.
  name: Namefi Balance API
  slug: namefi-io-balance-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The base-route API from Namefi — 2 operation(s) for base-route.
  name: Namefi Base Route API
  slug: namefi-io-base-route-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The ddns API from Namefi — 8 operation(s) for ddns.
  name: Namefi Ddns API
  slug: namefi-io-ddns-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The dns API from Namefi — 16 operation(s) for dns.
  name: Namefi Dns API
  slug: namefi-io-dns-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The domain-config API from Namefi — 1 operation(s) for domain-config.
  name: Namefi Domain Config API
  slug: namefi-io-domain-config-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The eip712 API from Namefi — 3 operation(s) for eip712.
  name: Namefi Eip712 API
  slug: namefi-io-eip712-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The oauth API from Namefi — 3 operation(s) for oauth.
  name: Namefi OAuth API
  slug: namefi-io-oauth-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The orders API from Namefi — 10 operation(s) for orders.
  name: Namefi Orders API
  slug: namefi-io-orders-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The outbound API from Namefi — 4 operation(s) for outbound.
  name: Namefi Outbound API
  slug: namefi-io-outbound-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The search API from Namefi — 4 operation(s) for search.
  name: Namefi Search API
  slug: namefi-io-search-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The siwe API from Namefi — 4 operation(s) for siwe.
  name: Namefi Siwe API
  slug: namefi-io-siwe-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The studio API from Namefi — 7 operation(s) for studio.
  name: Namefi Studio API
  slug: namefi-io-studio-api
- baseURL: https://api.namefi.io/v-next/
  baseurl_source: declared
  description: The user API from Namefi — 5 operation(s) for user.
  name: Namefi User API
  slug: namefi-io-user-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/namefi-io/capabilities/namefi-io-capability-edges.yml
  title: Namefi Business Capability Map
  type: CapabilityMap
  url: capabilities/namefi-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/namefi-io/agentic-access/namefi-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namefi-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/namefi-io/rate-limits/namefi-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/namefi-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/namefi-io/rules/namefi-io-rules.yml
  title: ''
  type: Spectral
  url: rules/namefi-io-rules.yml
- group: design
  href: https://artifacts.apis.io/namefi-io/vocabulary/namefi-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namefi-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/namefi-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://namefi.io/security
- group: auth
  href: https://artifacts.apis.io/namefi-io/authentication/namefi-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namefi-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/namefi-io/errors/namefi-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namefi-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/namefi-io/conformance/namefi-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namefi-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namefi-io/llms/namefi-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namefi-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/namefi-io/well-known/namefi-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/namefi-io-security.txt
- group: auth
  href: https://artifacts.apis.io/namefi-io/well-known/namefi-io-search-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/namefi-io-search-security.txt
- group: agent
  href: https://artifacts.apis.io/namefi-io/well-known/namefi-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namefi-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/namefi-io/hosts/namefi-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namefi-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/namefi-io/vendors/namefi-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namefi-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/namefi-io/packages/namefi-io-packages.yml
  title: ''
  type: SDKs
  url: packages/namefi-io-packages.yml
- group: build
  href: https://artifacts.apis.io/namefi-io/packages/namefi-io-packages.yml
  title: ''
  type: Packages
  url: packages/namefi-io-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namefi.io/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.namefi.io/
- group: start
  title: ''
  type: SignUp
  url: https://namefi.io/r/en/blog/register-domain-name
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namefi.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/d3servelabs
- group: company
  title: ''
  type: Blog
  url: https://blog.namefi.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.namefi.io/docs/03-getting-started/01-your-first-domain
- group: docs
  title: ''
  type: Documentation
  url: https://docs.namefi.io/
- group: docs
  title: ''
  type: APIReference
  url: https://namefi.io/developer
- group: auth
  href: https://artifacts.apis.io/namefi-io/security/namefi-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/namefi-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/namefi-io/security/namefi-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namefi-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namefi.io/
created: '2026-11-19'
description: Namefi is an ICANN‑accredited domain registrar that tokenizes internet domain names as NFTs, enabling trading, DeFi integration, and on‑chain management of DNS records. The platform offers AI‑agentic workflows for searching, registering, renewing, and configuring domains, with a focus on faster, cheaper, and more secure domain sales for the future internet.
image: https://namefi.io/og-image-simple.jpg
layout: provider
modified: '2026-11-19'
name: Namefi
nav: Providers
network: true
overview: 'Namefi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Admin API, Auth API, Balance API, and 12 more. Tagged areas include Domain Registrar, Tokenized Domains, AI Agents, and On‑chain Domains.


  The Namefi catalog on APIs.io includes 1 Spectral governance ruleset.


  Namefi''s developer surface includes authentication, signup flow, engineering blog, getting-started guide, documentation, API reference, and 24 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 1
  name: Namefi Rate Limits
  slug: namefi-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Namefi API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 4
  slug: namefi-io-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.16
  coverage:
    artifact_dirs: 22
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Namefi Authentication
  slug: namefi-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Namefi Domain Security
  slug: namefi-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Namefi Vulnerability Disclosure
  slug: namefi-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: namefi-io-admin-fetch-schema-and-query
  slug: namefi-io-admin-fetch-schema-and-query
  url: https://artifacts.apis.io/namefi-io/skills/namefi-io-admin-fetch-schema-and-query.md
- name: namefi-io-generate-studio-logo
  slug: namefi-io-generate-studio-logo
  url: https://artifacts.apis.io/namefi-io/skills/namefi-io-generate-studio-logo.md
- name: namefi-io-manage-user-preferences
  slug: namefi-io-manage-user-preferences
  url: https://artifacts.apis.io/namefi-io/skills/namefi-io-manage-user-preferences.md
- name: namefi-io-outbound-lead-workflow
  slug: namefi-io-outbound-lead-workflow
  url: https://artifacts.apis.io/namefi-io/skills/namefi-io-outbound-lead-workflow.md
slug: namefi-io
tags:
- Domain Registrar
- Tokenized Domains
- AI Agents
- On‑chain Domains
website: https://namefi.io/
---
