---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/passionfroot/rate-limits/passionfroot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/passionfroot-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.passionfroot.me/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.passionfroot.me/en/
- group: operate
  title: ''
  type: Support
  url: https://help.passionfroot.me/en/
- group: company
  title: ''
  type: Blog
  url: https://www.passionfroot.me/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.passionfroot.me/creator-pricing
- group: start
  title: ''
  type: SignUp
  url: https://workspace.passionfroot.me/select-workspace
- group: start
  title: ''
  type: Login
  url: https://workspace.passionfroot.me/select-workspace
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.passionfroot.me/en/articles/11570199-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.passionfroot.me/en/articles/11569203-privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/passionfroot
- group: auth
  href: https://artifacts.apis.io/passionfroot/security/passionfroot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passionfroot-domain-security.yml
- group: operate
  title: Passionfroot status (Checkly)
  type: StatusPage
  url: https://status.passionfroot.me/
- group: auth
  title: GDPR & Passionfroot
  type: Compliance
  url: https://help.passionfroot.me/en/articles/11570259-gdpr-passionfroot
- group: agent
  href: https://artifacts.apis.io/passionfroot/llms/passionfroot-llms.txt
  title: Help centre llms.txt (provider-published)
  type: LLMsTxt
  url: llms/passionfroot-llms.txt
- group: build
  href: https://artifacts.apis.io/passionfroot/packages/passionfroot-packages.yml
  title: First-party open-source npm packages
  type: Packages
  url: packages/passionfroot-packages.yml
- group: agent
  href: https://artifacts.apis.io/passionfroot/mcp/passionfroot-mcp.yml
  title: PostgreSQL MCP server (first-party open source; NOT a Passionfroot platform surface)
  type: MCPServer
  url: mcp/passionfroot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/passionfroot/skills/_index.yml
  title: postgres-query (provider-published skill for its own MCP server)
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/passionfroot/changelog/passionfroot-changelog.yml
  title: '@passionfroot/postgres-mcp release history'
  type: ChangeLog
  url: changelog/passionfroot-changelog.yml
- group: design
  href: https://artifacts.apis.io/passionfroot/lifecycle/passionfroot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/passionfroot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/passionfroot/conformance/passionfroot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/passionfroot-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/passionfroot/plans/passionfroot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/passionfroot-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/passionfroot/terms/passionfroot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/passionfroot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/passionfroot/privacy/passionfroot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/passionfroot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/passionfroot/compliance/passionfroot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/passionfroot-compliance.yml
- group: other
  href: https://artifacts.apis.io/passionfroot/eligibility/passionfroot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/passionfroot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/passionfroot/ai-preferences/passionfroot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/passionfroot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/passionfroot/data-license/passionfroot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/passionfroot-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Passionfroot is an end-user SaaS marketplace with no platform API — api., docs. and developers.passionfroot.me have no DNS record at all, /developers and /api 404 on the marketing site, and the workspace app talks to its own origin over a Rocicorp Zero sync endpoint (/api/zero/push) rather than a documented public interface.
  evidence:
  - status: 404
    url: https://www.passionfroot.me/developers
  - status: 404
    url: https://www.passionfroot.me/api
  - status: 404
    url: https://workspace.passionfroot.me/openapi.json
  - status: 0
    url: https://api.passionfroot.me/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Passionfroot is a Berlin-based platform for creator-led go-to-market (GTM), pairing a self-service marketplace where business, productivity, and thought-leadership creators sell sponsorships, ad placements, and brand collaborations with an AI agent ("Zest") that helps brands discover creators, plan campaigns, run outreach, process payments (via its FrootWallet), and measure performance across Twitter/X, YouTube, Instagram, TikTok, LinkedIn, Beehiiv, and Substack. Creators manage storefronts, pricing, bookings, invoicing, and payouts in one place; the company monetizes by taking a commission on completed deals rather than charging a subscription. As of this enrichment pass Passionfroot exposes no public developer API, SDK, or developer documentation — it is an end-user SaaS product, not an API provider. Its only public developer surface is open-source tooling extracted from its own stack and published under the @passionfroot npm scope: an MIT-licensed PostgreSQL MCP server with
  Prisma-aware schema introspection (plus a companion Agent Skill) and a Prisma-to-Zero schema generator. Those run against the operator''s own database and do not reach Passionfroot platform data.'
image: https://res.cloudinary.com/passionfroot/image/upload/w_1200,h_630,c_fill/f_jpg/website/og-image
layout: provider
mcp_servers:
- description: MCP server; 2 tools listed.
  name: PostgreSQL MCP server (first-party open source; NOT a Passionfroot platform surface)
  slug: postgres-mcp
modified: '2026-08-13'
name: Passionfroot
nav: Providers
network: true
overview: 'Passionfroot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Creator Economy, Marketplace, and Sponsorships.


  Passionfroot''s developer surface includes support, engineering blog, pricing, signup flow, changelog, and 23 more developer resources.'
plans:
- name: Passionfroot Plans Pricing
  plan_count: 1
  slug: passionfroot-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Passionfroot Rate Limits
  slug: passionfroot-rate-limits
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 19.5
      score: 17.3
      weight: 0.15
    base: 31.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.85
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.0
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 30.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/passionfroot/passionfroot-2026-08-07T191536.png
security:
- kind: domain-security
  name: Passionfroot Domain Security
  slug: passionfroot-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: postgres-query
  slug: passionfroot-postgres-query
  url: https://artifacts.apis.io/passionfroot/skills/passionfroot-postgres-query.md
slug: passionfroot
tags:
- Company
- Software-as-a-Service
- Creator Economy
- Marketplace
- Sponsorships
- Brand Partnerships
- Payments
- AI Agents
- Go-To-Market
website: https://www.passionfroot.me/
---
