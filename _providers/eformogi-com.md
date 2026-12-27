---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 4
  name: Eformogi Agentic Access
  operation_count: 72
  slug: eformogi-com-agentic-access
  summary_line: 72 operations · 35 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: User account management
  name: Eformogi Account API
  slug: eformogi-com-account-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Admin dashboard and user management
  name: Eformogi Admin API
  slug: eformogi-com-admin-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Machine-readable consent verification, scoped data access, and execution tracing for AI agents and integrations
  name: Eformogi Agent Protocol API
  slug: eformogi-com-agent-protocol-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Institutional consent and receipts
  name: Eformogi Consent API
  slug: eformogi-com-consent-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Document processing
  name: Eformogi Documents API
  slug: eformogi-com-documents-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: 'The family side of the issuer rail: the courses a school declared for a claimed learner, and folding them into the family-issued Witness Transcript.'
  name: Eformogi Family API
  slug: eformogi-com-family-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: 'The issuer rail: a school, microschool, or counselor that holds the learners enrolls, imports its roster, declares courses, asks teachers to co-sign, and reads its billing. The learner holds the recor'
  name: Eformogi Issuer API
  slug: eformogi-com-issuer-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Unauthenticated endpoints
  name: Eformogi Public API
  slug: eformogi-com-public-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Vault schema and protocol discovery
  name: Eformogi Schema API
  slug: eformogi-com-schema-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Profile sharing
  name: Eformogi Sharing API
  slug: eformogi-com-sharing-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: Health and status monitoring
  name: Eformogi System API
  slug: eformogi-com-system-api
- baseURL: https://eformogi.com
  baseurl_source: declared
  description: W3C Verifiable Credentials and DID
  name: Eformogi Trust API
  slug: eformogi-com-trust-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/eformogi-com/capabilities/eformogi-com-capability-edges.yml
  title: Eformogi Business Capability Map
  type: CapabilityMap
  url: capabilities/eformogi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eformogi-com/agentic-access/eformogi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eformogi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/eformogi-com/plans/eformogi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eformogi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/eformogi-com/rules/eformogi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eformogi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eformogi-com/vocabulary/eformogi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eformogi-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/eformogi-com/changelog/eformogi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eformogi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/eformogi-com/errors/eformogi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eformogi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eformogi-com/conformance/eformogi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eformogi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eformogi-com/llms/eformogi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eformogi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/eformogi-com/mcp/eformogi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eformogi-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eformogi-com/well-known/eformogi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eformogi-com-security.txt
- group: agent
  href: https://artifacts.apis.io/eformogi-com/well-known/eformogi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eformogi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eformogi-com/hosts/eformogi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eformogi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eformogi-com/vendors/eformogi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eformogi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eformogi.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://eformogi.com/status
- group: auth
  title: ''
  type: Security
  url: https://eformogi.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eformogi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://eformogi.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://eformogi.com/changelog
- group: auth
  href: https://artifacts.apis.io/eformogi-com/authentication/eformogi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eformogi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eformogi-com/security/eformogi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eformogi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eformogi-com/security/eformogi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eformogi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eformogi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eformogi.com/spec
- group: start
  title: ''
  type: GettingStarted
  url: https://eformogi.com/app/quickstart?src=landing-hero
- group: operate
  title: ''
  type: Support
  url: mailto:hello@eformogi.com
coverage:
  checked: '2026-11-06'
  detail: Documentation pages are JavaScript-rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: http://eformogi.com/spec
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: Eformogi provides a free, verifiable student transcript platform that records courses, projects, and jobs signed by teachers, counselors, or families. The service offers a public link without account requirements, supports state compliance forms, and publishes its record format as an open standard. It targets families, schools, counselors, colleges, and employers, emphasizing privacy and lifelong ownership of the transcript.
image: https://eformogi.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at eformogi.com.
  name: Eformogi MCP Server
  slug: eformogi-com-mcp-yml
modified: '2026-11-06'
name: Eformogi
nav: Providers
network: true
overview: 'Eformogi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Admin API, Agent Protocol API, and 9 more. Tagged areas include Education, Transcript, Free, Privacy, and Open Standard.


  The Eformogi catalog on APIs.io includes 1 Spectral governance ruleset.


  Eformogi''s developer surface includes changelog, pricing, API reference, authentication, documentation, getting-started guide, support, and 20 more developer resources.'
plans:
- name: Eformogi Plans Pricing
  plan_count: 4
  slug: eformogi-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Eformogi API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 5
  slug: eformogi-com-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 18.4
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.84
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 54.3
    developer_ergonomics: 32.6
    discoverability: 66.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Eformogi Authentication
  slug: eformogi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Eformogi Domain Security
  slug: eformogi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eformogi Vulnerability Disclosure
  slug: eformogi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eformogi-com
tags:
- Education
- Transcript
- Free
- Privacy
- Open Standard
website: https://eformogi.com/
---
