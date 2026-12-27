---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ISMS Copilot Agentic Access
  operation_count: 11
  slug: ismscopilot-com-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- baseURL: https://docs.ismscopilot.com
  baseurl_source: declared
  description: Public customer documentation. No auth.
  name: ISMS Copilot Docs API
  slug: ismscopilot-com-docs-api
- baseURL: https://www.ismscopilot.com
  baseurl_source: declared
  description: 'Unauthenticated GET JSON already published under /api/public. Responses send X-Robots-Tag: noindex.'
  name: ISMS Copilot Public Feeds API
  slug: ismscopilot-com-public-feeds-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/ismscopilot-com/agentic-access/ismscopilot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ismscopilot-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ismscopilot-com/plans/ismscopilot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ismscopilot-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ismscopilot-com/rules/ismscopilot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ismscopilot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ismscopilot-com/json-ld/ismscopilot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ismscopilot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ismscopilot-com/vocabulary/ismscopilot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ismscopilot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ismscopilot-com/data-model/ismscopilot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ismscopilot-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ismscopilot-com/changelog/ismscopilot-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ismscopilot-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/ismscopilot-com/conventions/ismscopilot-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ismscopilot-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ismscopilot.com/en
- group: auth
  title: ''
  type: Security
  url: https://trust.ismscopilot.com
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/authentication/ismscopilot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ismscopilot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ismscopilot-com/errors/ismscopilot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ismscopilot-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ismscopilot-com/conformance/ismscopilot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ismscopilot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ismscopilot-com/llms/ismscopilot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ismscopilot-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/well-known/ismscopilot-com-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ismscopilot-com-trust-security.txt
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/well-known/ismscopilot-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ismscopilot-com-security.txt
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/well-known/ismscopilot-com-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ismscopilot-com-platform-security.txt
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/well-known/ismscopilot-com-ismscopilot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ismscopilot-com-ismscopilot-security.txt
- group: agent
  href: https://artifacts.apis.io/ismscopilot-com/well-known/ismscopilot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ismscopilot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ismscopilot-com/hosts/ismscopilot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ismscopilot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ismscopilot-com/vendors/ismscopilot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ismscopilot-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ismscopilot.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ismscopilot.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.ismscopilot.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ismscopilot.com/docs/agents/run-your-grc-from-github-with-claude
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ismscopilot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ismscopilot.com</code
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ismscopilot.com/docs/api
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/security/ismscopilot-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ismscopilot-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/security/ismscopilot-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ismscopilot-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ismscopilot-com/security/ismscopilot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ismscopilot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ismscopilot.com/
created: '2026-11-12'
description: ISMS Copilot provides an AI‑powered assistant for ISO 27001, SOC 2, GDPR, NIS 2 and over 150 other compliance frameworks. It helps organizations draft policies, assess risks, and prepare audits faster via chat, API, MCP and embed integrations. The company is independent, bootstrapped, with no investors or board, focusing on GRC professionals.
image: https://www.ismscopilot.com/images/og-default.png
json_schemas:
- name: PublicFrameworksV1
  property_count: 5
  slug: ismscopilot-com-public-frameworks-v1
- name: PublicLoggedOutLandingsV1
  property_count: 3
  slug: ismscopilot-com-public-logged-out-landings-v1
- name: PublicMarkdownFeedV1
  property_count: 10
  slug: ismscopilot-com-public-markdown-feed-v1
jsonld:
- class_count: 7
  name: Ismscopilot Com Context
  property_count: 30
  slug: ismscopilot-com-context
layout: provider
modified: '2026-11-12'
name: ISMS Copilot
nav: Providers
network: true
overview: 'ISMS Copilot publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Docs API and Public Feeds API. Tagged areas include GRC, Artificial Intelligence, Compliance, ISO 27001, and SOC 2.


  The ISMS Copilot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ISMS Copilot''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 25 more developer resources.'
plans:
- name: ISMS Copilot Plans Pricing
  plan_count: 4
  slug: ismscopilot-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ISMS Copilot API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: ismscopilot-com-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 15.1
      score: 24.0
      weight: 0.15
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.05
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 71.8
    developer_ergonomics: 46.5
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 53.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ismscopilot-com/ismscopilot-com-2026-12-08T221349.png
security:
- kind: authentication
  name: ISMS Copilot Authentication
  slug: ismscopilot-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ISMS Copilot Domain Security
  slug: ismscopilot-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ISMS Copilot Vulnerability Disclosure
  slug: ismscopilot-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ISMS Copilot Trust Center
  slug: ismscopilot-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: ismscopilot-com
tags:
- GRC
- Artificial Intelligence
- Compliance
- ISO 27001
- SOC 2
website: https://ismscopilot.com/
---
