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
    consent_identity: signal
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
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Qapita Agentic Access
  operation_count: 100
  slug: qapita-agentic-access
  summary_line: 100 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Public status endpoints need no authentication and are cacheable for a few seconds. Administrative endpoints under /api/v1/admin are protected by Cloudflare Access.
  name: Status Platform API
  slug: status-platform-api
- baseURL: https://status.example.com/api/v1
  baseurl_source: spec
  description: The admin API from Qapita, for admin.
  name: Qapita Admin API
  slug: qapita-admin-api
- baseURL: https://status.example.com/api/v1
  baseurl_source: spec
  description: The public API from Qapita, for public.
  name: Qapita Public API
  slug: qapita-public-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/qapita/agentic-access/qapita-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qapita-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qapita/rules/qapita-rules.yml
  title: ''
  type: Spectral
  url: rules/qapita-rules.yml
- group: design
  href: https://artifacts.apis.io/qapita/json-ld/qapita-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qapita-context.jsonld
- group: design
  href: https://artifacts.apis.io/qapita/vocabulary/qapita-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qapita-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qapita/data-model/qapita-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qapita-data-model.yml
- group: design
  href: https://artifacts.apis.io/qapita/errors/qapita-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qapita-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qapita/conformance/qapita-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qapita-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qapita/llms/qapita-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qapita-llms.txt
- group: other
  href: https://artifacts.apis.io/qapita/hosts/qapita-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qapita-hosts.yml
- group: other
  href: https://artifacts.apis.io/qapita/vendors/qapita-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qapita-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.qapita.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qapita.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.qapita.com/blog/registered-investment-advisor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qapita.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qapita.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.qapita.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.qapita.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.qapita.com/in/blog/steps-to-set-up-esop
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qapita
- group: auth
  href: https://artifacts.apis.io/qapita/authentication/qapita-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qapita-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qapita/security/qapita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qapita-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qapita.com
coverage:
  checked: '2026-12-20'
  detail: Provider's status endpoint offers an OpenAPI file but its servers point to example.com, indicating it is not owned by Qapita
  evidence:
  - status: 200
    url: https://status.qapita.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Qapita provides equity management and cap table software for startups and private companies, offering tools for cap table management, 409A valuations, stock option administration, ASC 718 reporting, and liquidity solutions. Founded by a trio of experienced investors and technologists, Qapita aims to simplify ownership workflows, enable compliant reporting, and create a marketplace for equity liquidity. The platform serves founders, investors, employees, and advisors worldwide, delivering a single source of truth for equity data and facilitating fundraising, compliance, and exit planning.
image: https://cdn.prod.website-files.com/67cac9d84c7c5d94b6a424f2/69ce1ad4e3c3aa71d626bae4_Home_OG.png
jsonld:
- class_count: 13
  name: Qapita Context
  property_count: 63
  slug: qapita-context
layout: provider
modified: '2026-12-20'
name: Qapita
nav: Providers
network: true
overview: 'Qapita publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Admin API, Public API, and 1 more. Tagged areas include Company, Equity Management, Cap Table, Startup Tools, and Financial Software.


  The Qapita catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qapita''s developer surface includes signup flow, pricing, engineering blog, getting-started guide, authentication, and 17 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Qapita API Rules
  rule_count: 35
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 5
  slug: qapita-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.3
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Qapita Authentication
  slug: qapita-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qapita Domain Security
  slug: qapita-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: qapita
tags:
- Company
- Equity Management
- Cap Table
- Startup Tools
- Financial Software
website: https://www.qapita.com
---
