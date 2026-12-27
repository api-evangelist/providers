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
- group: company
  title: ''
  type: Blog
  url: https://www.fortra.com/blog
- group: auth
  href: https://artifacts.apis.io/vera/security/vera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vera.com
- group: other
  title: ''
  type: ProductPage
  url: https://www.fortra.com/platform/secure-collaboration
- group: operate
  title: ''
  type: ChangeLog
  url: https://hstechdocs.helpsystems.com/releasenotes/Content/_ProductPages/Vera/VeraReleaseNotes_MainPage.htm
- group: operate
  href: https://artifacts.apis.io/vera/changelog/vera-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vera-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vera/llms/vera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vera-llms.txt
- group: auth
  href: https://artifacts.apis.io/vera/security/vera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vera-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fortra.com/security/policy
- group: auth
  href: https://artifacts.apis.io/vera/security/vera-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vera-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fortra.com/security
- group: company
  title: ''
  type: Website
  url: https://secure.vera.com/
created: '2026-07-17'
description: Vera was a data-centric security company delivering information rights management (IRM) as a service, letting businesses encrypt, track, audit, and revoke access to files anywhere they travel, with an SDK and REST API for embedding AES 256-bit encryption and policy enforcement into applications. Backed by Amplify Partners, Battery Ventures, and Sutter Hill Ventures, Vera was acquired by HelpSystems (now Fortra) in December 2020 and lives on as Fortra's Digital Guardian Secure Collaboration product; its developer surface (SDK/REST API) is now available to Fortra customers rather than as a public developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vera.png
layout: provider
modified: '2026-10-06'
name: Vera
nav: Providers
network: true
overview: 'Vera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Data Security, Encryption, and Digital Rights Management.


  Vera''s developer surface includes engineering blog, changelog, and 10 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 11.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vera/vera-2026-09-02T165701.png
security:
- kind: domain-security
  name: Vera Domain Security
  slug: vera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vera Vulnerability Disclosure
  slug: vera-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Vera Trust Center
  slug: vera-trust-center
  summary_line: SOC 2 Type 2 (Digital Guardian product line, attested by Schellman & Company)
slug: vera
tags:
- Company
- Cybersecurity
- Data Security
- Encryption
- Digital Rights Management
- Information Rights Management
- Secure Collaboration
website: https://www.vera.com
---
