---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
  source:
  - authentication
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Durate Agentic Access
  operation_count: 10
  slug: durate-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Contact API from Durate, for contact.
  name: Durate Contact API
  slug: durate-contact-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Discord Webhook API from Durate, for discord webhook.
  name: Durate Discord Webhook API
  slug: durate-discord-webhook-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Durate Website API API from Durate, for durate website api.
  name: Durate Durate Website API
  slug: durate-durate-website-api-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Llms Full.txt API from Durate, for llms full.txt.
  name: Durate Llms Full.txt API
  slug: durate-llms-full-txt-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Llms.txt API from Durate, for llms.txt.
  name: Durate Llms.txt API
  slug: durate-llms-txt-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Mcp API from Durate, for mcp.
  name: Durate MCP API
  slug: durate-mcp-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Openapi.json API from Durate, for openapi.json.
  name: Durate Openapi.json API
  slug: durate-openapi-json-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Page Markdown API from Durate, for page markdown.
  name: Durate Page Markdown API
  slug: durate-page-markdown-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The Sitemap.xml API from Durate, for sitemap.xml.
  name: Durate Sitemap.xml API
  slug: durate-sitemap-xml-api
- baseURL: https://www.durate.com
  baseurl_source: declared
  description: The .well Known API from Durate, for .well known.
  name: Durate .well Known API
  slug: durate-well-known-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/durate/agentic-access/durate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/durate-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/durate/rate-limits/durate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/durate-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/durate/rules/durate-rules.yml
  title: ''
  type: Spectral
  url: rules/durate-rules.yml
- group: design
  href: https://artifacts.apis.io/durate/json-ld/durate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/durate-context.jsonld
- group: design
  href: https://artifacts.apis.io/durate/vocabulary/durate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/durate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/durate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/durate/data-model/durate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/durate-data-model.yml
- group: design
  href: https://artifacts.apis.io/durate/conventions/durate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/durate-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.durate.com/security
- group: operate
  href: https://artifacts.apis.io/durate/lifecycle/durate-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/durate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/durate/lifecycle/durate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/durate-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/durate/errors/durate-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/durate-error-codes.yml
- group: design
  href: https://artifacts.apis.io/durate/errors/durate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/durate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/durate/conformance/durate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/durate-conformance.yml
- group: other
  href: https://artifacts.apis.io/durate/overlays/durate-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/durate-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/durate/llms/durate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/durate-llms.txt
- group: other
  href: https://artifacts.apis.io/durate/a2a/durate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/durate-a2a.yml
- group: agent
  href: https://artifacts.apis.io/durate/well-known/durate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/durate-well-known.yml
- group: other
  href: https://artifacts.apis.io/durate/hosts/durate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/durate-hosts.yml
- group: build
  href: https://artifacts.apis.io/durate/integrations/durate-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/durate-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/durate/vendors/durate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/durate-vendors.yml
- group: auth
  href: https://artifacts.apis.io/durate/security/durate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/durate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/durate/security/durate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/durate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.durate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.durate.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.durate.com/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.durate.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.durate.com/resources/support
- group: operate
  title: ''
  type: Contact
  url: https://www.durate.com/contact
- group: start
  title: ''
  type: Login
  url: https://login.durate.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.durate.com/
- group: auth
  title: ''
  type: Security
  url: https://www.durate.com/security
- group: build
  title: ''
  type: Integrations
  url: https://www.durate.com/integrations
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.durate.com/legal/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.durate.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/durate/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@duratescheduling
created: '2026-12-15'
description: Durate is AI physician scheduling software for hospitals, health systems and physician groups. It generates full, balanced provider schedules, flags coverage gaps early, handles shift requests and swaps, and keeps scheduling, analytics, EHR integrations and payroll in one place. Founded in 2023, based in San Francisco and backed by Y Combinator. Its website publishes a small public developer surface, an OpenAPI-described website API, an MCP server and llms.txt indexes, documented on its Developers page.
image: https://www.durate.com/og-image.png
jsonld:
- class_count: 1
  name: Durate Context
  property_count: 1
  slug: durate-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.durate.com over streamable HTTP.
  name: Durate website MCP server
  slug: durate-website
modified: '2026-12-15'
name: Durate
nav: Providers
network: true
overview: 'Durate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Contact API, Discord Webhook API, Durate Website API, and 7 more. Tagged areas include Company, Healthcare, Physician Scheduling, Scheduling, and Workforce Management.


  The Durate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Durate''s developer surface includes documentation, engineering blog, support, YouTube channel, and 33 more developer resources.'
plans:
- name: Durate Plans Pricing
  plan_count: 0
  slug: durate-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Durate Rate Limits
  slug: durate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Durate API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: durate-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 12.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.59
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.5
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 59.7
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Durate Authentication
  slug: durate-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Durate Domain Security
  slug: durate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Durate Trust Center
  slug: durate-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 2
skills:
- name: contact-durate
  slug: durate-contact-durate
  url: https://artifacts.apis.io/durate/skills/durate-contact-durate.md
- name: discover-durate
  slug: durate-discover-durate
  url: https://artifacts.apis.io/durate/skills/durate-discover-durate.md
slug: durate
tags:
- Company
- Healthcare
- Physician Scheduling
- Scheduling
- Workforce Management
- Artificial Intelligence
- Y Combinator
website: https://www.durate.com/
---
