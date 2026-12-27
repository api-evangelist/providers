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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://arf.one
- group: company
  title: ''
  type: Blog
  url: https://arf.one/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://arf.one/blog/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arf.one/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://arf.one/credit-line-waitlist/
- group: operate
  title: ''
  type: Support
  url: mailto:info@arf.one
- group: auth
  title: ''
  type: Compliance
  url: https://arf.one/membership/
- group: design
  href: https://artifacts.apis.io/arf/conformance/arf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arf-conformance.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arf-one
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/arf_one
- group: auth
  href: https://artifacts.apis.io/arf/security/arf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arf-domain-security.yml
- group: other
  href: https://artifacts.apis.io/arf/privacy/arf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arf-privacy-policy.yml
created: '2026-07-17'
description: Arf is a Switzerland-regulated liquidity and settlement platform for cross-border payments, providing short-term, receivable-backed, revolving working capital to licensed payment institutions and money-transfer operators. Its core product, Arf Liquidity, lets payment companies settle across any corridor 24/7 without prefunding destination accounts, using regulated real-world-asset-backed digital assets and stablecoins (including USDC) for native on-ramp/off-ramp value transfer and real-time treasury management. Arf is a compliance-first, VQF self-regulatory-organization member serving only licensed financial institutions, and partners with Circle, Stellar, and Visa. This profile was surfaced as a 500 Global portfolio company and enriched from Arf's public web presence; Arf does not currently publish a public developer portal or API.
image: https://arf.one/wp-content/uploads/2024/08/arf.jpg
layout: provider
modified: '2026-07-18'
name: Arf
nav: Providers
network: true
overview: 'Arf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Cross-Border Payments, Settlement, and Liquidity.


  Arf''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 14.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arf/arf-2026-07-25T201131.png
security:
- kind: domain-security
  name: Arf Domain Security
  slug: arf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arf
tags:
- Company
- Payments
- Cross-Border Payments
- Settlement
- Liquidity
- Stablecoins
- Fintech
- Treasury Management
website: https://arf.one
---
