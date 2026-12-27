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
  url: https://www.anzen.com/blog
- group: auth
  href: https://artifacts.apis.io/anzen/security/anzen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anzen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/anzen/security/anzen-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anzen-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://anzen.com/security
- group: auth
  href: https://artifacts.apis.io/anzen/security/anzen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anzen-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://anzen.com/security
- group: company
  title: ''
  type: Website
  url: https://anzen.com
- group: company
  title: ''
  type: About
  url: https://anzen.com/company/about
- group: operate
  title: ''
  type: Support
  url: https://anzen.com/company/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anzen.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goanzen/
- group: other
  href: https://artifacts.apis.io/anzen/privacy/anzen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anzen-privacy-policy.yml
created: '2026-07-17'
description: 'Anzen Technologies builds AI-powered market access software for commercial insurance agencies. Its flagship product, Anzen Pro, automates the commercial insurance quoting workflow: intelligent market matching predicts which carriers are most likely to respond to a submission based on historical quoting data, automated submission routing delivers each submission to a carrier''s preferred channel (email, portal, or form), and submission intake extracts data from ACORDs, emails, and PDFs to generate branded client proposals in seconds. Anzen reports recovering roughly 80% of the time agency teams spend on administrative tasks and serves 200+ agencies while reducing errors-and-omissions exposure. The company holds a SOC 2 Type II attestation and anchors its security program on the NIST Cybersecurity Framework. Backed by a16z. No public developer API, documentation, or SDKs are published as of this enrichment pass.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/anzen.png
layout: provider
modified: '2026-10-06'
name: Anzen
nav: Providers
network: true
overview: 'Anzen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Commercial Insurance, and Insurance Agency.


  Anzen''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 16.6
      score: 15.3
      weight: 0.15
    base: 9.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anzen/anzen-2026-08-07T161433.png
security:
- kind: domain-security
  name: Anzen Domain Security
  slug: anzen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anzen Vulnerability Disclosure
  slug: anzen-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Anzen Trust Center
  slug: anzen-trust-center
  summary_line: SOC 2 Type II
slug: anzen
tags:
- Company
- Insurance
- Insurtech
- Commercial Insurance
- Insurance Agency
- Artificial Intelligence
- Automation
- Software-as-a-Service
website: https://anzen.com
---
