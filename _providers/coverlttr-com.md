---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP / SSE) that lets AI tools such as Claude, ChatGPT, Cursor, Windsurf, Claude Code and Gemini inspect uploaded CVs, check credit balances, estimate '
  name: Coverlttr MCP Server
  slug: coverlttr-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/coverlttr-com/plans/coverlttr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coverlttr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coverlttr-com/conventions/coverlttr-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coverlttr-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coverlttr-com/authentication/coverlttr-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coverlttr-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coverlttr-com/scopes/coverlttr-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coverlttr-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/coverlttr-com/conformance/coverlttr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coverlttr-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coverlttr-com/llms/coverlttr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coverlttr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coverlttr-com/well-known/coverlttr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coverlttr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coverlttr-com/hosts/coverlttr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coverlttr-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coverlttr-com/integrations/coverlttr-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coverlttr-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coverlttr-com/vendors/coverlttr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coverlttr-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coverlttr-com/security/coverlttr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coverlttr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coverlttr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.coverlttr.com/mcp
- group: operate
  title: ''
  type: Support
  url: https://www.coverlttr.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.coverlttr.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.coverlttr.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coverlttr.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.coverlttr.com/login?mode=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coverlttr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coverlttr.com/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/coverlttr
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/coverlttr
- group: build
  title: ''
  type: ChromeExtension
  url: https://chromewebstore.google.com/detail/coverlttr/ibciccbclnighmnjceiihdefljcggndd
- group: commercial
  href: https://artifacts.apis.io/coverlttr-com/terms/coverlttr-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coverlttr-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coverlttr-com/privacy/coverlttr-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coverlttr-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coverlttr-com/eligibility/coverlttr-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coverlttr-com-eligibility.yml
created: '2026-11-04'
description: Coverlttr is an AI cover letter tool that turns a job seeker's CV and a job description into a tailored, editable cover letter grounded in the candidate's experience and the role's stated requirements. It supports importing job listings (including from LinkedIn), choosing job market, language and writing style, templates, a Chrome extension, and a remote MCP server (com.coverlttr/coverlttr, https://mcp.coverlttr.com/mcp, listed in the official MCP Registry) to generate, tailor and export cover letters and manage saved jobs, templates and files from AI assistants.
image: https://www.coverlttr.com/brand/og-image/1.png
layout: provider
modified: '2026-11-04'
name: Coverlttr
nav: Providers
network: true
overview: 'Coverlttr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cover Letters, Job Search, Careers, and Artificial Intelligence.


  Coverlttr''s developer surface includes authentication, documentation, support, FAQ, engineering blog, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Coverlttr Plans Pricing
  plan_count: 9
  slug: coverlttr-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Coverlttr Rate Limits
  slug: coverlttr-com-rate-limits
scopes:
- name: Coverlttr Scopes
  scope_count: 2
  slug: coverlttr-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coverlttr Authentication
  slug: coverlttr-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coverlttr Domain Security
  slug: coverlttr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coverlttr-com
tags:
- Company
- Cover Letters
- Job Search
- Careers
- Artificial Intelligence
- Writing
- MCP
website: https://www.coverlttr.com/
---
