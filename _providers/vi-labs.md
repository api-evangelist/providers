---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: An OAuth-protected Model Context Protocol endpoint served from the vi.co host and advertised through RFC 9728 protected resource metadata. It is the WordPress MCP adapter running on the Vi Labs corpor
  name: Vi Labs MCP Server
  slug: vi-labs-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/vi-labs/security/vi-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vi-labs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vi-labs/security/vi-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vi-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vi.co/
- group: company
  title: ''
  type: Blog
  url: https://vi.co/learn/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://vi.co/learn/blog/feed/
- group: operate
  title: ''
  type: Contact
  url: https://vi.co/contact-vi/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vi.co/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vi.co/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vi-technologies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vi
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Vi_Labs_AI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Vi_Labs_AI
- group: company
  title: ''
  type: Careers
  url: https://vi.co/careers/
- group: auth
  href: https://artifacts.apis.io/vi-labs/security/vi-labs-trust-center.yml
  title: ''
  type: Compliance
  url: security/vi-labs-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/vi-labs/mcp/vi-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vi-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vi-labs/well-known/vi-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vi-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vi-labs/authentication/vi-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vi-labs-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vi-labs/scopes/vi-labs-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vi-labs-scopes.yml
- group: design
  href: https://artifacts.apis.io/vi-labs/conformance/vi-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vi-labs-conformance.yml
- group: design
  href: https://artifacts.apis.io/vi-labs/conventions/vi-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vi-labs-conventions.yml
- group: operate
  href: https://artifacts.apis.io/vi-labs/rate-limits/vi-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vi-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vi-labs/plans/vi-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vi-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vi-labs/lifecycle/vi-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vi-labs-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/vi-labs/packages/vi-labs-packages.yml
  title: ''
  type: Packages
  url: packages/vi-labs-packages.yml
- group: agent
  href: https://artifacts.apis.io/vi-labs/llms/vi-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vi-labs-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vi-labs/terms/vi-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vi-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vi-labs/privacy/vi-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vi-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vi-labs/eligibility/vi-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vi-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vi-labs/ai-preferences/vi-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vi-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vi-labs/data-license/vi-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vi-labs-data-license.yml
created: '2026-09-02'
description: 'Vi Labs (vi.co) is a New York-headquartered enterprise AI company for health, founded in 2011 and led by co-founder and CEO Omri Yoffe, with offices in Brooklyn, Los Angeles, Boston and Tel Aviv. Its platform is an AI orchestration layer for healthcare systems, payers, biopharma and wellness enterprises, built on the Vi Data Web — a privacy-safe network of de-identified patient and member profiles enriched with behavioral and consumer signals — and delivered through four applications: Vi Activate (patient acquisition and targeting), Vi Engage (predictive patient and provider engagement), Vi Operate (an agentic suite for operational workflows) and Vi Pulse (analytics and ROI reporting). The company says it serves more than 100 enterprise customers and supports over 190 million lives, and in May 2026 it completed a $145M transaction at a $1.64B valuation. Vi Labs publishes no developer program, documentation or machine-readable API contract; its only anonymously reachable machine
  surface is an OAuth-protected Model Context Protocol endpoint served from vi.co and advertised through RFC 8414 and RFC 9728 metadata.'
image: https://vi.co/wp-content/uploads/2023/12/vi-social-share-light.png
layout: provider
mcp_servers:
- description: Vi Labs serves a live, OAuth-protected Model Context Protocol endpoint from its own host at https://vi.co/wp-json/mcp/mcp-oauth-server. It was discovered through RFC 9728 protected resource metadata p
  name: Vi Labs MCP Server
  slug: vi-labs-mcp-server
modified: '2026-09-02'
name: Vi Labs
nav: Providers
network: true
overview: 'Vi Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Health, Healthcare, and Life Sciences.


  Vi Labs'' developer surface includes engineering blog, YouTube channel, authentication, and 27 more developer resources.'
plans:
- name: Vi Labs Plans Pricing
  plan_count: 0
  slug: vi-labs-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Vi Labs Rate Limits
  slug: vi-labs-rate-limits
scopes:
- name: Vi Labs Scopes
  scope_count: 1
  slug: vi-labs-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 12.1
      score: 25.6
      weight: 0.15
    base: 22.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vi-labs/vi-labs-2026-10-11T132925.png
security:
- kind: authentication
  name: Vi Labs Authentication
  slug: vi-labs-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vi Labs Domain Security
  slug: vi-labs-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Vi Labs Trust Center
  slug: vi-labs-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 27701:2019, HIPAA, HITRUST
slug: vi-labs
tags:
- Company
- Artificial Intelligence
- Health
- Healthcare
- Life Sciences
- Pharmaceuticals
- Patient Engagement
- Enterprise AI
- AI Agents
- MCP
- Data
website: https://vi.co/
---
