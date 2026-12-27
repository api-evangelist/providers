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
- group: company
  title: ''
  type: Website
  url: https://lifesite.co
- group: company
  title: ''
  type: Blog
  url: https://www.lifesite.co/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.lifesite.co/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://support.lifesite.co/
- group: start
  title: ''
  type: SignUp
  url: https://www.lifesitevault.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lifesite.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lifesite.co/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.lifesite.co/blog/category/release-notes/
- group: operate
  href: https://artifacts.apis.io/lifesite/changelog/lifesite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lifesite-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lifesite/llms/lifesite-llms.txt
  title: LifeSite llms.txt
  type: LLMsTxt
  url: llms/lifesite-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifesite/llms/lifesite-tokenx-llms.txt
  title: TokenX llms.txt
  type: LLMsTxt
  url: llms/lifesite-tokenx-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifesite/well-known/lifesite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifesite-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lifesite/well-known/lifesite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lifesite-security.txt
- group: auth
  href: https://artifacts.apis.io/lifesite/security/lifesite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lifesite-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lifesitevault.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/lifesite/security/lifesite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifesite-domain-security.yml
created: '2026-07-17'
description: 'LifeSite is a data protection and digital asset company that helps organizations safeguard sensitive information, simplify compliance, and digitally verify ownership. Its Vault product is an encrypted store for personally identifiable, financial, and health information used by both enterprises and families to organize and collaborate on vital documents. TokenX, its Web3 arm, tokenizes real-world assets — critical minerals, carbon credits, and sports and consumer goods — so provenance and ownership can be authenticated without blockchain expertise. A Wellness product covers health, testing, and vaccination tracking for enterprises and events, and a Platform offering exposes LifeSite''s building blocks and APIs for partners building tailored data-management applications. LifeSite is sales-led: the Platform APIs are described publicly but no developer portal, API reference, or specification is published, and access is arranged through a demo request.'
image: https://www.lifesite.co/wp-content/uploads/2023/02/cropped-lifesite-logo_512x512-192x192.png
layout: provider
modified: '2026-07-19'
name: LifeSite
nav: Providers
network: true
overview: 'LifeSite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Protection, Document Management, Digital Vault, and Identity.


  LifeSite''s developer surface includes engineering blog, support, signup flow, changelog, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifesite/lifesite-2026-07-25T225047.png
security:
- kind: domain-security
  name: LifeSite Domain Security
  slug: lifesite-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: LifeSite Vulnerability Disclosure
  slug: lifesite-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: lifesite
tags:
- Company
- Data Protection
- Document Management
- Digital Vault
- Identity
- Tokenization
- Web3
- Compliance
- Health Tech
- Fintech
website: https://lifesite.co
---
