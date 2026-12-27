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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.walletstudio.com
- group: company
  title: ''
  type: Blog
  url: https://www.walletstudio.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.walletstudio.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/missmp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/missmoneypennytechnologies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/81034721
- group: design
  title: ''
  type: Webhooks
  url: https://www.walletstudio.com/technology
- group: agent
  href: https://artifacts.apis.io/wallet-studio/well-known/wallet-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wallet-studio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wallet-studio/security/wallet-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallet-studio-domain-security.yml
- group: design
  href: https://artifacts.apis.io/wallet-studio/conformance/wallet-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wallet-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wallet-studio/llms/wallet-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallet-studio-llms.txt
- group: other
  href: https://artifacts.apis.io/wallet-studio/privacy/wallet-studio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wallet-studio-privacy-policy.yml
created: '2026-07-17'
description: Wallet Studio, built by Miss Moneypenny Technologies GmbH, is a no-code SaaS platform for creating, deploying, and managing Apple Wallet and Google Wallet passes. Aimed primarily at insurance carriers, it turns policy administration, claims, and CRM systems into wallet-based customer engagement channels reaching the four billion people who already carry a digital wallet, without replacing existing backend infrastructure. The platform offers visual pass editors with one-click publishing, prebuilt insurance templates, integrated automation, a REST API and webhooks for connecting to third-party systems, and authenticated links to portals and value-added services. Hosting is GDPR-compliant and the company describes the platform as certified for enterprise security standards. Backed by Earlybird, the company raised roughly EUR 7 million in 2025. There is no public developer portal, API reference, or OpenAPI specification; the REST API is provisioned per customer.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wallet-studio.png
layout: provider
modified: '2026-07-21'
name: Wallet Studio
nav: Providers
network: true
overview: 'Wallet Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Wallet, Apple Wallet, Google Wallet, and Passes.


  Wallet Studio''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 16.6
      score: 8.5
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 12.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wallet-studio/wallet-studio-2026-09-02T170411.png
security:
- kind: domain-security
  name: Wallet Studio Domain Security
  slug: wallet-studio-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wallet-studio
tags:
- Company
- Digital Wallet
- Apple Wallet
- Google Wallet
- Passes
- Insurance
- Insurtech
- Software-as-a-Service
- No-Code
- Fintech
- REST API
- Webhook
- Customer Engagement
- GDPR
website: https://www.walletstudio.com
---
