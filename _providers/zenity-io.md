---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Zenity Agentic Access
  operation_count: 6
  slug: zenity-io-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- baseURL: https://zenity.io
  baseurl_source: declared
  description: The .well Known API from Zenity, for .well known.
  name: Zenity .well Known API
  slug: zenity-io-well-known-api
- baseURL: https://labs.zenity.io
  baseurl_source: declared
  description: The Health API from Zenity, for health.
  name: Zenity Health API
  slug: zenity-io-health-api
- baseURL: https://labs.zenity.io
  baseurl_source: declared
  description: The Markdown API from Zenity, for markdown.
  name: Zenity Markdown API
  slug: zenity-io-markdown-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/zenity-io/agentic-access/zenity-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenity-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/zenity-io/rules/zenity-io-rules.yml
  title: ''
  type: Spectral
  url: rules/zenity-io-rules.yml
- group: design
  href: https://artifacts.apis.io/zenity-io/conventions/zenity-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenity-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://zenity.io/company/trust-center
- group: auth
  href: https://artifacts.apis.io/zenity-io/security/zenity-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zenity-io-trust-center.yml
- group: design
  href: https://artifacts.apis.io/zenity-io/errors/zenity-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zenity-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zenity-io/conformance/zenity-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenity-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zenity-io/llms/zenity-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenity-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/zenity-io/well-known/zenity-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenity-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/zenity-io/hosts/zenity-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zenity-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/zenity-io/integrations/zenity-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zenity-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zenity-io/vendors/zenity-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zenity-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://zenity.io/company/trust-center
- group: auth
  title: ''
  type: Security
  url: https://zenity.io/use-cases/business-needs/security
- group: company
  title: ''
  type: Newsroom
  url: https://zenity.io/company/newsroom
- group: auth
  href: https://artifacts.apis.io/zenity-io/security/zenity-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenity-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zenity.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenity.io
- group: company
  title: ''
  type: Blog
  url: https://zenity.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zenity.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zenity.io/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://zenity.io/company/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenitysec
- group: other
  title: ''
  type: APICatalog
  url: https://zenity.io/.well-known/api-catalog
created: '2026-12-09'
description: 'Zenity is an AI agent security and governance platform for enterprises, providing full-lifecycle coverage across SaaS, cloud and endpoint environments: discovery and inventory of AI agents and copilots, posture management, AI detection and response, guardian agents, and an MCP gateway. Its enterprise APIs are authenticated and documented only to customers; publicly it serves small machine-readable APIs that export its marketing site and Zenity Labs research as markdown for agents.'
image: https://cdn.sanity.io/images/bqvkdjz2/production/1bc16e849b7424ef742f3d1913e196de5315137d-1920x1080.png
layout: provider
modified: '2026-12-09'
name: Zenity
nav: Providers
network: true
overview: 'Zenity publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: .well Known API, Health API, and Markdown API. Tagged areas include Company, AI Security, AI Agents, Governance, and Security.


  The Zenity catalog on APIs.io includes 1 Spectral governance ruleset.


  Zenity''s developer surface includes documentation, engineering blog, support, and 21 more developer resources.'
plans:
- name: Zenity Plans Pricing
  plan_count: 0
  slug: zenity-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Zenity Rate Limits
  slug: zenity-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Zenity API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: zenity-io-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    base: 33.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 44.9
    developer_ergonomics: 16.3
    discoverability: 85.7
    operational_transparency: 14.3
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
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Zenity Domain Security
  slug: zenity-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Zenity Trust Center
  slug: zenity-io-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: zenity-io
tags:
- Company
- AI Security
- AI Agents
- Governance
- Security
- Low-Code
- Copilot
website: https://zenity.io
---
