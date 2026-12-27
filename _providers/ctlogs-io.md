---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CTlogs.io Agentic Access
  operation_count: 5
  slug: ctlogs-io-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Remote MCP connector exposing read-only Certificate Transparency lookup tools to AI assistants, as advertised on ctlogs.io.
  name: CTlogs.io MCP Connector
  slug: ctlogs-io-mcp
- baseURL: https://api.ctlogs.io
  baseurl_source: declared
  description: The Certs API from CTlogs.io — 1 operation(s) for certs.
  name: CTlogs.io Certs API
  slug: ctlogs-io-certs-api
- baseURL: https://api.ctlogs.io
  baseurl_source: declared
  description: The Me API from CTlogs.io — 1 operation(s) for me.
  name: CTlogs.io Me API
  slug: ctlogs-io-me-api
- baseURL: https://api.ctlogs.io
  baseurl_source: declared
  description: The Search API from CTlogs.io — 1 operation(s) for search.
  name: CTlogs.io Search API
  slug: ctlogs-io-search-api
- baseURL: https://api.ctlogs.io
  baseurl_source: declared
  description: The Stats API from CTlogs.io — 1 operation(s) for stats.
  name: CTlogs.io Stats API
  slug: ctlogs-io-stats-api
- baseURL: https://api.ctlogs.io
  baseurl_source: declared
  description: The Subdomains API from CTlogs.io — 1 operation(s) for subdomains.
  name: CTlogs.io Subdomains API
  slug: ctlogs-io-subdomains-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/ctlogs-io/capabilities/ctlogs-io-capability-edges.yml
  title: CTlogs.io Business Capability Map
  type: CapabilityMap
  url: capabilities/ctlogs-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ctlogs-io/agentic-access/ctlogs-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ctlogs-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ctlogs-io/rate-limits/ctlogs-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ctlogs-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ctlogs-io/plans/ctlogs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ctlogs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-io/rules/ctlogs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ctlogs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-io/json-ld/ctlogs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ctlogs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ctlogs-io/vocabulary/ctlogs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ctlogs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ctlogs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-io/data-model/ctlogs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ctlogs-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-io/conventions/ctlogs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ctlogs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-io/lifecycle/ctlogs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ctlogs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-io/errors/ctlogs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ctlogs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ctlogs-io/conformance/ctlogs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctlogs-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/ctlogs-io/overlays/ctlogs-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ctlogs-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ctlogs-io/llms/ctlogs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctlogs-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ctlogs-io/mcp/ctlogs-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ctlogs-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ctlogs-io/mcp/ctlogs-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ctlogs-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ctlogs-io/well-known/ctlogs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ctlogs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ctlogs-io/hosts/ctlogs-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ctlogs-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ctlogs-io/vendors/ctlogs-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ctlogs-io-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ctlogs.io</div
- group: auth
  href: https://artifacts.apis.io/ctlogs-io/authentication/ctlogs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ctlogs-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ctlogs.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ctlogs.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://ctlogs.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://ctlogs.io/blog
- group: operate
  title: ''
  type: FAQ
  url: https://ctlogs.io/faq
- group: start
  title: ''
  type: Login
  url: https://ctlogs.io/member/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ctlogs.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ctlogs.io/privacy
- group: other
  title: ''
  type: Imprint
  url: https://ctlogs.io/imprint
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ABTdomain
- group: auth
  href: https://artifacts.apis.io/ctlogs-io/security/ctlogs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctlogs-io-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ctlogs-io/terms/ctlogs-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ctlogs-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ctlogs-io/privacy/ctlogs-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ctlogs-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ctlogs-io/eligibility/ctlogs-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ctlogs-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ctlogs-io/ai-preferences/ctlogs-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ctlogs-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ctlogs-io/data-license/ctlogs-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ctlogs-io-data-license.yml
created: '2026-11-04'
description: CTlogs.io is a Certificate Transparency search service operated by Lyalpha GmbH (Düsseldorf, Germany; HRB 106435, Amtsgericht Düsseldorf). It indexes publicly-trusted TLS certificates from major CT logs and offers structured search by exact hostname or SHA-256 fingerprint (issuer, validity window, names on the certificate), a live check of the certificate a host serves right now, and CA certificate lookups. It provides a subscription REST API at https://api.ctlogs.io authenticated with an X-API-Key header, an MCP server at https://mcp.ctlogs.io/mcp, and free single-purpose web tools. It comes from the same team as DomainKits.
image: https://ctlogs.io/og.png?v=4
json_schemas:
- name: Bucket
  property_count: 4
  slug: ctlogs-io-bucket
- name: Envelope
  property_count: 5
  slug: ctlogs-io-envelope
jsonld:
- class_count: 3
  name: Ctlogs Io Context
  property_count: 12
  slug: ctlogs-io-context
layout: provider
mcp_servers:
- description: Official remote MCP connector from CTlogs.io (Lyalpha GmbH) giving AI assistants read-only Certificate Transparency lookups over the same index as the CTlogs.io site and API. Streamable HTTP transport
  name: CTlogs.io MCP Connector
  slug: ctlogs-io-mcp-connector
modified: '2026-11-04'
name: CTlogs.io
nav: Providers
network: true
overview: 'CTlogs.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Certs API, Me API, Search API, and 3 more. Tagged areas include Company, Certificate Transparency, TLS Certificates, SSL, and Security.


  The CTlogs.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CTlogs.io''s developer surface includes authentication, documentation, pricing, engineering blog, FAQ, and 33 more developer resources.'
plans:
- name: CTlogs.io Plans Pricing
  plan_count: 4
  slug: ctlogs-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 9
  name: CTlogs.io Rate Limits
  slug: ctlogs-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CTlogs.io API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: ctlogs-io-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 53.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.59
  coverage:
    artifact_dirs: 36
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: CTlogs.io Authentication
  slug: ctlogs-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: CTlogs.io Domain Security
  slug: ctlogs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: ctlogs-io-certificate-lookup
  slug: ctlogs-io-certificate-lookup
  url: https://artifacts.apis.io/ctlogs-io/skills/ctlogs-io-certificate-lookup.md
- name: ctlogs-io-subdomain-discovery
  slug: ctlogs-io-subdomain-discovery
  url: https://artifacts.apis.io/ctlogs-io/skills/ctlogs-io-subdomain-discovery.md
slug: ctlogs-io
tags:
- Company
- Certificate Transparency
- TLS Certificates
- SSL
- Security
- PKI
- Domains
- MCP
website: https://ctlogs.io/
---
