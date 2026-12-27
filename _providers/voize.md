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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/voize/security/voize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voize.ai
- group: company
  title: ''
  type: About
  url: https://www.voize.ai/us/about
- group: company
  title: ''
  type: Blog
  url: https://www.voize.ai/us/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.voize.ai/
- group: auth
  href: https://artifacts.apis.io/voize/security/voize-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voize-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.voize.ai/us/bug-bounty
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voize.ai/us/datenschutz
- group: start
  title: ''
  type: SignUp
  url: https://www.voize.ai/us/book-a-demo
- group: agent
  href: https://artifacts.apis.io/voize/llms/voize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voize-llms.txt
- group: other
  href: https://artifacts.apis.io/voize/privacy/voize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voize-privacy-policy.yml
created: '2026-07-17'
description: voize is a German healthcare AI company (voize GmbH) building a voice-documentation platform for long-term care, skilled nursing, and disability-support facilities. Caregivers speak naturally on a smartphone during patient care and voize's on-device and cloud speech models convert the free speech into structured, categorized entries that sync bi-directionally in real time into the facility's electronic health record (EHR) system. The product reduces documentation burden for nursing staff, works offline, recognizes patient names and corrects grammar, and integrates directly with major EHRs used in skilled nursing. voize is backed by HV Capital and operates in Germany and the United States. It ships a mobile application rather than a public developer API, but exposes EHR integrations, a trust center, and a vulnerability disclosure / bug bounty program on its public surface.
image: https://www.voize.ai/favicon.ico
layout: provider
modified: '2026-07-21'
name: voize
nav: Providers
network: true
overview: 'voize is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Speech Recognition, and Voice Documentation.


  voize''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 11.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voize/voize-2026-09-02T170211.png
security:
- kind: domain-security
  name: voize Domain Security
  slug: voize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: voize Vulnerability Disclosure
  slug: voize-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: voize Trust Center
  slug: voize-trust-center
  summary_line: trust center published
slug: voize
tags:
- Company
- Healthcare
- Artificial Intelligence
- Speech Recognition
- Voice Documentation
- Nursing
- Electronic Health Records
- Long-Term Care
website: https://www.voize.ai
---
