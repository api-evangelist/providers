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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: SecurityTrails Agentic Access
  operation_count: 26
  slug: securitytrails-agentic-access
  summary_line: 26 operations · 7 acting
api_count: 4
apis:
- description: SecurityTrails provides comprehensive domain, DNS, WHOIS, and IP intelligence data. It offers current and historical records, enabling security teams to investigate cyber threats, monitor digital asse
  name: SecurityTrails
  slug: securitytrails
- baseURL: https://api.securitytrails.com/v2
  baseurl_source: declared
  description: The Assets API from SecurityTrails, for assets.
  name: SecurityTrails Assets API
  slug: securitytrails-assets-api
- baseURL: https://api.securitytrails.com/v2
  baseurl_source: declared
  description: The Company API from SecurityTrails, for company.
  name: SecurityTrails Company API
  slug: securitytrails-company-api
- baseURL: https://api.securitytrails.com/v1
  baseurl_source: declared
  description: The Downloads API from SecurityTrails, for downloads.
  name: SecurityTrails Downloads API
  slug: securitytrails-downloads-api
- baseURL: https://api.securitytrails.com/v2
  baseurl_source: declared
  description: The Exposures API from SecurityTrails, for exposures.
  name: SecurityTrails Exposures API
  slug: securitytrails-exposures-api
- baseURL: https://api.securitytrails.com/v2
  baseurl_source: declared
  description: The Project API from SecurityTrails, for project.
  name: SecurityTrails Project API
  slug: securitytrails-project-api
- baseURL: https://api.securitytrails.com/v2/action_center
  baseurl_source: declared
  description: The Reports API from SecurityTrails, for reports.
  name: SecurityTrails Reports API
  slug: securitytrails-reports-api
- baseURL: https://api.securitytrails.com/v2/action_center
  baseurl_source: declared
  description: The Reports Async API from SecurityTrails, for reports async.
  name: SecurityTrails Reports Async API
  slug: securitytrails-reports-async-api
- baseURL: https://api.securitytrails.com/v2
  baseurl_source: declared
  description: The Rules API from SecurityTrails, for rules.
  name: SecurityTrails Rules API
  slug: securitytrails-rules-api
- baseURL: https://api.securitytrails.com/v2
  baseurl_source: declared
  description: The Signatures API from SecurityTrails, for signatures.
  name: SecurityTrails Signatures API
  slug: securitytrails-signatures-api
- baseURL: https://api.securitytrails.com/v2
  baseurl_source: declared
  description: The Tagging API from SecurityTrails, for tagging.
  name: SecurityTrails Tagging API
  slug: securitytrails-tagging-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/securitytrails/agentic-access/securitytrails-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/securitytrails-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/securitytrails/rules/securitytrails-rules.yml
  title: ''
  type: Spectral
  url: rules/securitytrails-rules.yml
- group: design
  href: https://artifacts.apis.io/securitytrails/json-ld/securitytrails-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/securitytrails-context.jsonld
- group: design
  href: https://artifacts.apis.io/securitytrails/vocabulary/securitytrails-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/securitytrails-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/securitytrails/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/securitytrails/data-model/securitytrails-data-model.yml
  title: ''
  type: DataModel
  url: data-model/securitytrails-data-model.yml
- group: operate
  href: https://artifacts.apis.io/securitytrails/changelog/securitytrails-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/securitytrails-changelog.yml
- group: auth
  href: https://artifacts.apis.io/securitytrails/authentication/securitytrails-authentication.yml
  title: ''
  type: Authentication
  url: authentication/securitytrails-authentication.yml
- group: design
  href: https://artifacts.apis.io/securitytrails/errors/securitytrails-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/securitytrails-problem-types.yml
- group: design
  href: https://artifacts.apis.io/securitytrails/conformance/securitytrails-conformance.yml
  title: ''
  type: Conformance
  url: conformance/securitytrails-conformance.yml
- group: agent
  href: https://artifacts.apis.io/securitytrails/llms/securitytrails-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/securitytrails-llms.txt
- group: auth
  href: https://artifacts.apis.io/securitytrails/well-known/securitytrails-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/securitytrails-status-security.txt
- group: agent
  href: https://artifacts.apis.io/securitytrails/well-known/securitytrails-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/securitytrails-well-known.yml
- group: other
  href: https://artifacts.apis.io/securitytrails/hosts/securitytrails-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/securitytrails-hosts.yml
- group: build
  href: https://artifacts.apis.io/securitytrails/integrations/securitytrails-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/securitytrails-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/securitytrails/vendors/securitytrails-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/securitytrails-vendors.yml
- group: build
  href: https://artifacts.apis.io/securitytrails/packages/securitytrails-packages.yml
  title: ''
  type: SDKs
  url: packages/securitytrails-packages.yml
- group: build
  href: https://artifacts.apis.io/securitytrails/packages/securitytrails-packages.yml
  title: ''
  type: Packages
  url: packages/securitytrails-packages.yml
- group: auth
  href: https://artifacts.apis.io/securitytrails/security/securitytrails-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/securitytrails-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://securitytrails.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.securitytrails.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.securitytrails.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.securitytrails.com/docs/overview
- group: operate
  title: ''
  type: Support
  url: https://status.securitytrails.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://securitytrails.com/corp/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://securitytrails.com/corp/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://securitytrails.com/corp/privacy-policy
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-19'
  detail: Documentation is served as rendered HTML with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.securitytrails.com/llms.txt
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: SecurityTrails provides comprehensive domain, DNS, WHOIS, and IP intelligence data. It offers current and historical records, enabling security teams to investigate cyber threats, monitor digital assets, and perform forensic analysis. The platform delivers extensive datasets for threat hunting, brand protection, and risk mitigation across the internet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/securitytrails.png
jsonld:
- class_count: 120
  name: Securitytrails Context
  property_count: 278
  slug: securitytrails-context
layout: provider
modified: '2026-05-28'
name: SecurityTrails
nav: Providers
network: true
overview: 'SecurityTrails publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assets API, Company API, Downloads API, and 8 more. Tagged areas include Security, Public APIs, API, Cyber Threat Intelligence, and Security Data.


  The SecurityTrails catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SecurityTrails'' developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, pricing, and 21 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: SecurityTrails API Rules
  rule_count: 49
  severity_counts:
    error: 33
    hint: 0
    info: 6
    warn: 10
  slug: securitytrails-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.03
  coverage:
    artifact_dirs: 23
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 52.9
    discoverability: 80.4
    operational_transparency: 23.8
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/securitytrails/securitytrails-2026-10-11T192623.png
security:
- kind: authentication
  name: SecurityTrails Authentication
  slug: securitytrails-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SecurityTrails Domain Security
  slug: securitytrails-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: securitytrails-assets-retrieve-and-read
  slug: securitytrails-assets-retrieve-and-read
  url: https://artifacts.apis.io/securitytrails/skills/securitytrails-assets-retrieve-and-read.md
- name: securitytrails-exposures-investigate
  slug: securitytrails-exposures-investigate
  url: https://artifacts.apis.io/securitytrails/skills/securitytrails-exposures-investigate.md
- name: securitytrails-manage-static-assets
  slug: securitytrails-manage-static-assets
  url: https://artifacts.apis.io/securitytrails/skills/securitytrails-manage-static-assets.md
- name: securitytrails-tagging-add-and-bulk-tag
  slug: securitytrails-tagging-add-and-bulk-tag
  url: https://artifacts.apis.io/securitytrails/skills/securitytrails-tagging-add-and-bulk-tag.md
slug: securitytrails
tags:
- Security
- Public APIs
- API
- Cyber Threat Intelligence
- Security Data
- Attack Surface Intelligence
- DNS
- WHOIS - Security - Public APIs
website: https://securitytrails.com/
---
