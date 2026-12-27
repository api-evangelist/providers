---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: DomainKits Agentic Access
  operation_count: 27
  slug: domainkits-com-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 1
apis:
- baseURL: https://premium-api.domainkits.com/api/v1
  baseurl_source: declared
  description: Search newly registered, active, aged, expired, deleted and for-sale domains, look up WHOIS, DNS, reverse nameserver, IP and registrar data, inspect certificate transparency logs, generate typosquat v
  name: DomainKits REST API
  slug: domainkits-rest-api
- description: Hosted MCP server that gives AI assistants the DomainKits domain data as tools, covering lifecycle search, WHOIS, DNS, availability, pricing, backlinks, trends and saved monitors. It works without a k
  name: DomainKits MCP Server
  slug: domainkits-mcp-server
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/domainkits-com/overlays/domainkits-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/domainkits-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/domainkits-com/agentic-access/domainkits-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/domainkits-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/domainkits-com/rate-limits/domainkits-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domainkits-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/domainkits-com/rules/domainkits-com-rules.yml
  title: ''
  type: Spectral
  url: rules/domainkits-com-rules.yml
- group: design
  href: https://artifacts.apis.io/domainkits-com/json-ld/domainkits-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/domainkits-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/domainkits-com/vocabulary/domainkits-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/domainkits-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/domainkits-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/domainkits-com/data-model/domainkits-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domainkits-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/domainkits-com/cli/domainkits-com-cli.yml
  title: ''
  type: CLI
  url: cli/domainkits-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/domainkits-com/changelog/domainkits-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/domainkits-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/domainkits-com/conventions/domainkits-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domainkits-com-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://domainkits.com/dev/status
- group: design
  href: https://artifacts.apis.io/domainkits-com/lifecycle/domainkits-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domainkits-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/domainkits-com/errors/domainkits-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domainkits-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/domainkits-com/conformance/domainkits-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domainkits-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/domainkits-com/integrations/domainkits-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/domainkits-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/domainkits-com/packages/domainkits-com-packages.yml
  title: ''
  type: SDKs
  url: packages/domainkits-com-packages.yml
- group: build
  href: https://artifacts.apis.io/domainkits-com/packages/domainkits-com-packages.yml
  title: ''
  type: Packages
  url: packages/domainkits-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/domainkits-com/authentication/domainkits-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domainkits-com-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/domainkits-com/plans/domainkits-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domainkits-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/domainkits-com/llms/domainkits-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domainkits-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/domainkits-com/mcp/domainkits-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/domainkits-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/domainkits-com/well-known/domainkits-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domainkits-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/domainkits-com/hosts/domainkits-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/domainkits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/domainkits-com/vendors/domainkits-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/domainkits-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://domainkits.com/login
- group: auth
  href: https://artifacts.apis.io/domainkits-com/security/domainkits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domainkits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://domainkits.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://domainkits.com/dev
- group: docs
  title: ''
  type: Documentation
  url: https://domainkits.com/dev/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://domainkits.com/dev/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://domainkits.com/dev
- group: commercial
  title: ''
  type: Pricing
  url: https://domainkits.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://domainkits.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://domainkits.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://domainkits.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://domainkits.com/register
- group: operate
  title: ''
  type: Contact
  url: mailto:info@domainkits.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ABTdomain
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@domainkitscom
- group: company
  title: ''
  type: About
  url: https://domainkits.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://domainkits.com/privacy
created: '2026-11-05'
description: DomainKits is a domain intelligence platform that follows domain names from registration through active use to expiration and deletion. It offers search over newly registered, active, aged, expired, deleted and for-sale domains, WHOIS and DNS lookups, certificate transparency, typosquat detection and registration trends through a REST API, SDKs, a command-line client and a hosted MCP server. It is operated by Lyalpha GmbH in Düsseldorf, Germany, and built by ABTdomain.
image: https://domainkits.com/assets/images/domainkits-social-card.png
json_schemas:
- name: CtCertsResponse
  property_count: 3
  slug: domainkits-com-ct-certs-response
- name: CtSubdomainsResponse
  property_count: 3
  slug: domainkits-com-ct-subdomains-response
- name: ExpiredItem
  property_count: 13
  slug: domainkits-com-expired-item
- name: HostnameSearchResponse
  property_count: 4
  slug: domainkits-com-hostname-search-response
- name: NrdsItem
  property_count: 11
  slug: domainkits-com-nrds-item
- name: TyposquatResponse
  property_count: 9
  slug: domainkits-com-typosquat-response
jsonld:
- class_count: 16
  name: Domainkits Com Context
  property_count: 48
  slug: domainkits-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.domainkits.com over streamable HTTP; 30 tools listed.
  name: DomainKits MCP
  slug: domainkits-mcp
modified: '2026-12-25'
name: DomainKits
nav: Providers
network: true
overview: 'DomainKits publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API, and 1 more. Tagged areas include Domain, Search, Data, Investment, and Marketing.


  The DomainKits catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DomainKits'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: DomainKits Plans Pricing
  plan_count: 6
  slug: domainkits-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 40
  name: DomainKits Rate Limits
  slug: domainkits-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: DomainKits API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 7
  slug: domainkits-com-rules
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.34
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 38.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DomainKits Authentication
  slug: domainkits-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DomainKits Domain Security
  slug: domainkits-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: check-a-name-across-tlds
  slug: domainkits-com-check-a-name-across-tlds
  url: https://artifacts.apis.io/domainkits-com/skills/domainkits-com-check-a-name-across-tlds.md
- name: find-expiring-domains
  slug: domainkits-com-find-expiring-domains
  url: https://artifacts.apis.io/domainkits-com/skills/domainkits-com-find-expiring-domains.md
- name: watch-a-brand-for-lookalike-domains
  slug: domainkits-com-watch-a-brand-for-lookalike-domains
  url: https://artifacts.apis.io/domainkits-com/skills/domainkits-com-watch-a-brand-for-lookalike-domains.md
slug: domainkits-com
tags:
- Domain
- Search
- Data
- Investment
- Marketing
- WHOIS
- DNS
- Brand Protection
- MCP
website: https://domainkits.com/
---
