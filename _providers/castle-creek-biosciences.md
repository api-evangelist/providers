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
  href: https://artifacts.apis.io/castle-creek-biosciences/well-known/castle-creek-biosciences-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/castle-creek-biosciences-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/castle-creek-biosciences/well-known/castle-creek-biosciences-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/castle-creek-biosciences-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/castle-creek-biosciences/hosts/castle-creek-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/castle-creek-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/castle-creek-biosciences/vendors/castle-creek-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/castle-creek-biosciences-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://castlecreekbio.com/about/leadership/
- group: auth
  href: https://artifacts.apis.io/castle-creek-biosciences/security/castle-creek-biosciences-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/castle-creek-biosciences-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/castle-creek-biosciences/security/castle-creek-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/castle-creek-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://castlecreekbio.com
- group: docs
  title: ''
  type: Documentation
  url: https://castlecreekbio.com/technology/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://castlecreekbio.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://castlecreekbio.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/castle-creek-biosciences/terms/castle-creek-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/castle-creek-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/castle-creek-biosciences/privacy/castle-creek-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/castle-creek-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/castle-creek-biosciences/eligibility/castle-creek-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/castle-creek-biosciences-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/castle-creek-biosciences/data-license/castle-creek-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/castle-creek-biosciences-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://castlecreekbio.com
  - status: 200
    url: https://www.hiive.com/securities/castle-creek-biosciences-stock
  reason: no-developer-program
  state: none
created: '2026-10-07'
description: Castle Creek Biosciences is a late‑stage biotechnology company developing autologous fibroblast‑based gene therapies for rare genetic skin disorders such as dystrophic epidermolysis bullosa. The firm conducts a registrational trial of its lead candidate D‑Fi and aims to create transformative, personalized treatments for patients with severe genetic diseases. It operates from Exton, Pennsylvania, and focuses on both ex vivo and in vivo approaches to deliver durable therapeutic outcomes.
image: http://castlecreekbio.com/wp-content/uploads/2020/03/CCB-Logo-500x500-1.png
layout: provider
modified: '2026-10-07'
name: Castle Creek Biosciences
nav: Providers
network: true
overview: 'Castle Creek Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Gene Therapy, Regenerative Medicine, Healthcare, and Biotech Company.


  Castle Creek Biosciences'' developer surface includes documentation and 15 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/castle-creek-biosciences/castle-creek-biosciences-2026-11-03T123454.png
security:
- kind: domain-security
  name: Castle Creek Biosciences Domain Security
  slug: castle-creek-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Castle Creek Biosciences Vulnerability Disclosure
  slug: castle-creek-biosciences-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: castle-creek-biosciences
tags:
- Biotechnology
- Gene Therapy
- Regenerative Medicine
- Healthcare
- Biotech Company
website: https://castlecreekbio.com
---
