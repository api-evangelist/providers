---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The agent-callable commerce surface of the PBS Biotech online store. Implemented by Shopify on the company's own shoppbsbiotech.com host and advertised by the store's own /llms.txt, /agents.md and /ro
  name: PBS Biotech Store Agent Commerce (UCP/MCP)
  slug: pbs-biotech-store-agent-commerce
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/pbs-biotech/security/pbs-biotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pbs-biotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pbsbiotech.com/
- group: operate
  title: ''
  type: Support
  url: https://pbsbiotech.com/customer-support-portal
- group: operate
  title: ''
  type: HelpCenter
  url: https://pbsbiotech.com/help-center
- group: start
  title: ''
  type: Login
  url: https://pbsbiotech.com/vertical-wheel-scaling-calculator-sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://pbsbiotech.com/service-plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pbsbiotech.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shoppbsbiotech.com/policies/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pbs-biotech-inc.
- group: agent
  href: https://artifacts.apis.io/pbs-biotech/llms/pbs-biotech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pbs-biotech-llms.txt
- group: agent
  href: https://artifacts.apis.io/pbs-biotech/well-known/pbs-biotech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pbs-biotech-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pbs-biotech/mcp/pbs-biotech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pbs-biotech-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pbs-biotech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/pbs-biotech/authentication/pbs-biotech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pbs-biotech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pbs-biotech/scopes/pbs-biotech-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pbs-biotech-scopes.yml
- group: design
  href: https://artifacts.apis.io/pbs-biotech/conventions/pbs-biotech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pbs-biotech-conventions.yml
- group: design
  href: https://artifacts.apis.io/pbs-biotech/conventions/pbs-biotech-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pbs-biotech-conventions.yml
- group: design
  href: https://artifacts.apis.io/pbs-biotech/errors/pbs-biotech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pbs-biotech-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/pbs-biotech/rate-limits/pbs-biotech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pbs-biotech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pbs-biotech/plans/pbs-biotech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pbs-biotech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pbs-biotech/changelog/pbs-biotech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pbs-biotech-changelog.yml
- group: design
  href: https://artifacts.apis.io/pbs-biotech/lifecycle/pbs-biotech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pbs-biotech-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pbs-biotech/conformance/pbs-biotech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pbs-biotech-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pbs-biotech/conformance/pbs-biotech-conformance.yml
  title: ''
  type: Compliance
  url: conformance/pbs-biotech-conformance.yml
- group: other
  href: https://artifacts.apis.io/pbs-biotech/privacy/pbs-biotech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pbs-biotech-privacy-policy.yml
created: '2026-08-26'
description: 'PBS Biotech, Inc. is a Camarillo, California manufacturer of single-use Vertical-Wheel bioreactor systems for cell and gene therapy manufacturing, scaling from 0.1 L benchtop vessels (PBS-Mini 0.1, PBS-Mini 0.5, MiniPRO) through 3 L, 15 L and 80 L production systems (PBS-3, PBS-15, PBS-80), together with single-use vessels, perfusion consumables, process development (CDO) services, field service and service plans. The company is a hardware and consumables business, not a software vendor: it publishes no developer program, no REST/GraphQL API and no machine-readable contract for its bioreactor control software, whose releases are documented only as versioned PDF release notes. Its one genuinely machine-callable, agent-facing surface is its own online store at shoppbsbiotech.com, a Shopify-hosted storefront that serves an llms.txt/agents.md agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and an anonymous MCP endpoint at /api/ucp/mcp
  exposing 13 catalog, cart, checkout and order tools for agent-driven purchase of PBS Biotech consumables.'
image: https://cdn.prod.website-files.com/62cc627d7fe73059b1484e97/6375797b9b37d215da32705e_PBS_Wing_Logo_1375C-p-500.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at shoppbsbiotech.com; 13 tools listed.
  name: PBS Biotech Store Agent Commerce (UCP/MCP)
  slug: pbs-biotech-store-agent-commerce-ucp-mcp
modified: '2026-08-26'
name: PBS Biotech
nav: Providers
network: true
overview: 'PBS Biotech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Bioprocessing, and Cell Therapy.


  PBS Biotech''s developer surface includes support, pricing, authentication, changelog, and 21 more developer resources.'
plans:
- name: PBS Biotech Plans Pricing
  plan_count: 0
  slug: pbs-biotech-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: PBS Biotech Rate Limits
  slug: pbs-biotech-rate-limits
scopes:
- name: PBS Biotech Scopes
  scope_count: 4
  slug: pbs-biotech-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    base: 25.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 28.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pbs-biotech/pbs-biotech-2026-09-02T150924.png
security:
- kind: authentication
  name: PBS Biotech Authentication
  slug: pbs-biotech-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PBS Biotech Domain Security
  slug: pbs-biotech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pbs-biotech-order-consumables
  slug: pbs-biotech-order-consumables
  url: https://artifacts.apis.io/pbs-biotech/skills/pbs-biotech-order-consumables.md
slug: pbs-biotech
tags:
- Company
- Life Sciences
- Biotechnology
- Bioprocessing
- Cell Therapy
- Laboratory Equipment
- Manufacturing
- E-Commerce
- Agentic Commerce
- MCP
website: https://pbsbiotech.com/
---
