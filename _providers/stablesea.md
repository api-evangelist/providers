---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api-sandbox.stablesea.com/v1
  baseurl_source: declared
  description: The Liquidity Providers API from Stablesea — 2 operation(s) for liquidity providers.
  name: Stablesea Liquidity Providers API
  slug: stablesea-liquidity-providers-api
- baseURL: https://api-sandbox.stablesea.com/v1
  baseurl_source: declared
  description: The Organizations API from Stablesea — 11 operation(s) for organizations.
  name: Stablesea Organizations API
  slug: stablesea-organizations-api
artifact_total: 8
collections:
- collection_type: open
  name: Stable Sea Terminal Liquidity Providers API
  slug: open-stablesea-liquidity-providers-api
- collection_type: open
  name: Stable Sea Terminal Liquidity Providers Organizations API
  slug: open-stablesea-organizations-api
common:
- group: agent
  href: https://artifacts.apis.io/stablesea/skills/stablesea-place-payout-order.md
  title: ''
  type: AgentSkill
  url: skills/stablesea-place-payout-order.md
- group: agent
  href: https://artifacts.apis.io/stablesea/mcp/stablesea-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stablesea-mcp.yml
- group: other
  href: https://artifacts.apis.io/stablesea/overlays/stablesea-terminal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stablesea-terminal-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/stablesea/security/stablesea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stablesea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stablesea.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.stablesea.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stablesea.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stablesea.com/api-reference
- group: start
  title: ''
  type: SignUp
  url: https://app.stablesea.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.stablesea.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.stablesea.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stablesea.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stablesea.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://careers.stablesea.com/
created: '2026-07-17'
description: Stable Sea is a financial technology platform providing global cash management and liquidity for companies building in stablecoins. The Stable Sea Terminal lets businesses consolidate on-chain and off-chain accounts, settle money across 40+ countries, run fiat-to-stablecoin on/off-ramps for transactions up to $50M, earn yield through tokenized money-market funds, and hold Bitcoin in insured custody. The Stable Sea Terminal API is a bearer-authenticated REST API (OpenAPI 3.1) for managing organizations, liquidity providers and exchange rates, external payment instruments, offerings, quotes, and payout orders — with idempotent writes on all create operations. Surfaced as a Kindred Ventures portfolio company and enriched into the API Evangelist network.
image: https://framerusercontent.com/images/Z7eNpaGMVcjn2gmGRb3QxFnqnE.png
layout: provider
modified: '2026-07-21'
name: Stablesea
nav: Providers
network: true
overview: 'Stablesea publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Liquidity Providers API and Organizations API. Tagged areas include Company, Stablecoins, Payments, Cash Management, and Treasury.


  The Stablesea catalog on APIs.io includes 1 Spectral governance ruleset.


  Stablesea''s developer surface includes documentation, API reference, signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Stablesea API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 1
  slug: stablesea-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 19.5
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 36.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stablesea/stablesea-2026-09-02T160657.png
security:
- kind: authentication
  name: Stablesea Authentication
  slug: stablesea-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stablesea Domain Security
  slug: stablesea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: place-payout-order
  slug: stablesea-place-payout-order
  url: https://artifacts.apis.io/stablesea/skills/stablesea-place-payout-order.md
slug: stablesea
tags:
- Company
- Stablecoins
- Payments
- Cash Management
- Treasury
- Cross-Border Payments
- Liquidity
- Fintech
- On-Off Ramp
- Cryptocurrency
website: https://www.stablesea.com/
---
