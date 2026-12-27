---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/seekout/plans/seekout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seekout-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.seekout.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.seekout.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.seekout.com
- group: agent
  href: https://artifacts.apis.io/seekout/mcp/seekout-mcp.yml
  title: SeekOut MCP
  type: MCPServer
  url: mcp/seekout-mcp.yml
- group: agent
  href: https://artifacts.apis.io/seekout/well-known/seekout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seekout-well-known.yml
- group: auth
  href: https://artifacts.apis.io/seekout/well-known/seekout-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seekout-security.txt
- group: agent
  href: https://artifacts.apis.io/seekout/llms/seekout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seekout-llms.txt
- group: auth
  href: https://artifacts.apis.io/seekout/security/seekout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seekout-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/seekout/security/seekout-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seekout-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/seekout
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.seekout.com/
- group: company
  title: ''
  type: Blog
  url: https://www.seekout.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.seekout.com/release-notes
- group: operate
  title: ''
  type: Support
  url: https://support.seekout.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.seekout.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.seekout.com/free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seekout.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seekout.com/privacy
- group: commercial
  href: https://artifacts.apis.io/seekout/terms/seekout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seekout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seekout/privacy/seekout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seekout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seekout/compliance/seekout-compliance.yml
  title: ''
  type: Attestations
  url: compliance/seekout-compliance.yml
- group: other
  href: https://artifacts.apis.io/seekout/eligibility/seekout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seekout-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/seekout/data-license/seekout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seekout-data-license.yml
created: '2026-07-17'
description: SeekOut is an agentic AI recruiting platform, founded in 2017 and headquartered in Bellevue, Washington, that helps talent acquisition teams source, screen, and engage candidates at scale across a database of 1B+ candidate profiles. Its products include SeekOut Recruit (AI sourcing, screening, and personalized outreach), SeekOut Spot (an AI recruiting service pairing agentic AI with expert recruiters), SeekOut Sam (AI inbound applicant evaluation), and SeekOut MCP, a hosted Model Context Protocol server that brings 14 built-in recruiting workflows into Claude, ChatGPT, Gemini, and Microsoft 365 Copilot. SeekOut is used by 750+ customers including Microsoft, DocuSign, Sony, and Thomson Reuters.
image: https://www.seekout.com/hubfs/seekout-logo.svg
layout: provider
mcp_servers:
- description: Hosted MCP server that exposes SeekOut's recruiting platform (1B+ candidate profiles across 6 data sources) to MCP-compatible AI assistants. 14 built-in recruiting workflows.
  name: SeekOut MCP
  slug: seekout
modified: '2026-10-06'
name: SeekOut
nav: Providers
network: true
overview: 'SeekOut is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Talent Acquisition, Human Resources, and Sourcing.


  SeekOut''s developer surface includes engineering blog, changelog, support, pricing, signup flow, and 19 more developer resources.'
plans:
- name: SeekOut Plans Pricing
  plan_count: 5
  slug: seekout-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 18.8
      score: 20.3
      weight: 0.15
    base: 25.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seekout/seekout-2026-09-02T154749.png
security:
- kind: domain-security
  name: SeekOut Domain Security
  slug: seekout-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SeekOut Vulnerability Disclosure
  slug: seekout-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: seekout
tags:
- Company
- Recruiting
- Talent Acquisition
- Human Resources
- Sourcing
- Artificial Intelligence
- Candidate Search
- MCP
- Recruiting Automation
website: https://www.seekout.com
---
