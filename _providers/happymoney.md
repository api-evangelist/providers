---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://happymoney.com/articles
- group: company
  title: ''
  type: BlogRSS
  url: https://happymoney.com/articles/rss.xml
- group: company
  title: Happy Money Website
  type: Website
  url: https://happymoney.com
- group: operate
  title: Help Center
  type: Support
  url: https://happymoney.com/support
- group: company
  title: Press & News
  type: Blog
  url: https://happymoney.com/press
- group: commercial
  title: Terms & Legal
  type: TermsOfService
  url: https://happymoney.com/privacy-and-legal
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://happymoney.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/happymoney/security/happymoney-domain-security.yml
  title: Domain Security Posture
  type: DomainSecurity
  url: security/happymoney-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/happymoney/well-known/happymoney-well-known.yml
  title: Well-Known Discovery Probe
  type: WellKnown
  url: well-known/happymoney-well-known.yml
- group: other
  href: https://artifacts.apis.io/happymoney/privacy/happymoney-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/happymoney-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/happymoney/eligibility/happymoney-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/happymoney-eligibility.yml
created: '2026-07-17'
description: Happy Money is a consumer finance company offering fully digital unsecured personal loans, best known for The Payoff Loan, aimed at helping members consolidate and pay off high-interest credit card debt. Loans are funded through a network of community-focused credit unions, banks, and asset managers rather than by Happy Money itself. The company has served over 350,000 customers and facilitated more than $7 billion in personal loans, and operates the industry's first end-to-end API for unsecured lending, offered to lending partners through a gated partner portal rather than as a public self-serve developer product. This API Evangelist profile was seeded as a portfolio-company lead (Anthemis) and enriched from Happy Money's public web presence; its lending API surface is partner-gated and not publicly documented.
image: https://happymoney.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Happy Money
nav: Providers
network: true
overview: 'Happy Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Personal Loans, and Debt Consolidation.


  Happy Money''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/happymoney/happymoney-2026-07-25T220654.png
security:
- kind: domain-security
  name: Happy Money Domain Security
  slug: happymoney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: happymoney
tags:
- Company
- Fintech
- Lending
- Personal Loans
- Debt Consolidation
- Consumer Finance
- Credit Union
- Financial Services
website: https://happymoney.com
---
