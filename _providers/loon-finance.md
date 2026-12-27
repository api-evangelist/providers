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
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Loon Finance Agentic Access
  operation_count: 3
  slug: loon-finance-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://loon.finance
  baseurl_source: spec
  conformant_ops: 1
  description: Independent monthly reserve attestation reports.
  name: Loon Finance Attestations API
  slug: loon-finance-attestations-api
- baseURL: https://loon.finance
  baseurl_source: spec
  description: On-chain CADC mint events per chain.
  name: Loon Finance Issuances API
  slug: loon-finance-issuances-api
- baseURL: https://loon.finance
  baseurl_source: spec
  conformant_ops: 1
  description: Circulating and total CADC supply, overall and per chain.
  name: Loon Finance Supply API
  slug: loon-finance-supply-api
artifact_total: 11
collections:
- collection_type: open
  name: Loon CADC Transparency Attestations API
  slug: open-loon-finance-attestations-api
- collection_type: open
  name: Loon CADC Transparency Attestations Issuances API
  slug: open-loon-finance-issuances-api
- collection_type: open
  name: Loon CADC Transparency Attestations Supply API
  slug: open-loon-finance-supply-api
common:
- group: other
  href: https://artifacts.apis.io/loon-finance/overlays/loon-finance-transparency-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/loon-finance-transparency-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/loon-finance/agentic-access/loon-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loon-finance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/loon-finance/security/loon-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loon-finance-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://loon.finance/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/loon-finance/security/loon-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loon-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loon.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://loon.finance/cadc-partners
- group: company
  title: ''
  type: Blog
  url: https://loon.finance/blog
- group: operate
  title: ''
  type: Support
  url: https://loon.finance/support-centre
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loon.finance/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loon.finance/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LoonFinance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loonfinance/
- group: agent
  href: https://artifacts.apis.io/loon-finance/llms/loon-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loon-finance-llms.txt
- group: agent
  href: https://artifacts.apis.io/loon-finance/well-known/loon-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loon-finance-well-known.yml
- group: auth
  href: https://artifacts.apis.io/loon-finance/well-known/loon-finance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loon-finance-security.txt
- group: agent
  href: https://artifacts.apis.io/loon-finance/mcp/loon-finance-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/loon-finance-mcp.yml
- group: design
  href: https://artifacts.apis.io/loon-finance/conventions/loon-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loon-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/loon-finance/data-model/loon-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loon-finance-data-model.yml
- group: design
  href: https://artifacts.apis.io/loon-finance/conformance/loon-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loon-finance-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://loon.finance/transparency
- group: agent
  href: https://artifacts.apis.io/loon-finance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/loon-finance/terms/loon-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loon-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loon-finance/privacy/loon-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loon-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loon-finance/compliance/loon-finance-compliance.yml
  title: ''
  type: Attestations
  url: compliance/loon-finance-compliance.yml
- group: other
  href: https://artifacts.apis.io/loon-finance/eligibility/loon-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loon-finance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/loon-finance/data-license/loon-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loon-finance-data-license.yml
created: '2026-07-17'
description: Loon is a Calgary-based fintech and the issuer of CADC, a regulated, fiat-backed stablecoin pegged 1:1 to the Canadian dollar. Reserves are held in segregated cash deposits at ATB Financial and attested independently every month by HDCPA Professional Corporation, with FINTRAC compliance and a prospectus pre-filed with the Alberta Securities Commission. CADC is issued on Ethereum, Base, Polygon, Arbitrum, Linea, and Solana, and Loon acquired the token from Paytrie (launched 2021, $200M+ in cumulative volume). Loon publishes a small public, unauthenticated Transparency API exposing live circulating supply per chain, on-chain issuance (mint) events, and the monthly reserve-attestation history, backed by an llms.txt, a security.txt disclosure policy, and a public transparency dashboard.
image: https://loon.finance/apple-touch-icon.png
layout: provider
modified: '2026-07-20'
name: Loon Finance
nav: Providers
network: true
overview: 'Loon Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Attestations API, Issuances API, and Supply API. Tagged areas include Company, Fintech, Stablecoins, Cryptocurrency, and Payments.


  The Loon Finance catalog on APIs.io includes 1 Spectral governance ruleset.


  Loon Finance''s developer surface includes documentation, engineering blog, support, and 24 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Loon Finance API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: loon-finance-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    base: 44.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.89
  coverage:
    artifact_dirs: 27
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 82.6
    contract_governance: 31.8
    contract_quality: 54.2
    developer_ergonomics: 18.0
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/loon-finance/loon-finance-2026-07-25T225523.png
security:
- kind: domain-security
  name: Loon Finance Domain Security
  slug: loon-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Loon Finance Vulnerability Disclosure
  slug: loon-finance-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Check CADC supply and reserve backing
  slug: loon-finance-check-cadc-reserves
  url: https://artifacts.apis.io/loon-finance/skills/loon-finance-check-cadc-reserves.md
slug: loon-finance
tags:
- Company
- Fintech
- Stablecoins
- Cryptocurrency
- Payments
- Canada
- Digital Dollar
- Blockchain
- Transparency
- Stablecoin Issuance
website: https://loon.finance/
---
