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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/brafinder-com/well-known/brafinder-com-brafinder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brafinder-com-brafinder-security.txt
- group: auth
  href: https://artifacts.apis.io/brafinder-com/security/brafinder-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/brafinder-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/brafinder-com/conformance/brafinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brafinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brafinder-com/llms/brafinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brafinder-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/brafinder-com/well-known/brafinder-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brafinder-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/brafinder-com/well-known/brafinder-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brafinder-com-security.txt
- group: agent
  href: https://artifacts.apis.io/brafinder-com/well-known/brafinder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brafinder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/brafinder-com/hosts/brafinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brafinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/brafinder-com/vendors/brafinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brafinder-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brafinder.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brafinder.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.brafinder.com/guides
- group: auth
  href: https://artifacts.apis.io/brafinder-com/security/brafinder-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brafinder-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brafinder-com/security/brafinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brafinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brafinder.com/
- group: commercial
  href: https://artifacts.apis.io/brafinder-com/terms/brafinder-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brafinder-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brafinder-com/privacy/brafinder-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brafinder-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brafinder-com/eligibility/brafinder-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brafinder-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brafinder-com/ai-preferences/brafinder-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brafinder-com-ai-preferences.yml
coverage:
  checked: '2026-11-03'
  detail: BraFinder provides a consumer‑facing size‑finder website with no public API.
  evidence:
  - status: 200
    url: https://www.brafinder.com/guides
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: BraFinder helps consumers find bras that truly fit by aggregating real fit data across 12 brands and 34 size translations. The service offers a free, no‑account‑required size‑finder, guides, and product recommendations, covering over 1,500 bras including large‑cup options often omitted by retailers. It aims to simplify bra shopping with accurate sizing and brand comparisons.
image: https://www.brafinder.com/opengraph-image?83733642a239165d
layout: provider
modified: '2026-11-02'
name: BraFinder
nav: Providers
network: true
overview: 'BraFinder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bra Finder, E-Commerce, Fashion, Size‑finder, and Consumer Tech.


  BraFinder''s developer surface includes documentation and 18 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 17.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.56
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BraFinder Domain Security
  slug: brafinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BraFinder Vulnerability Disclosure
  slug: brafinder-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brafinder-com
tags:
- Bra Finder
- E-Commerce
- Fashion
- Size‑finder
- Consumer Tech
website: https://brafinder.com/
---
