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
- group: auth
  href: https://artifacts.apis.io/surefire-cyber/security/surefire-cyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surefire-cyber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.surefirecyber.com/
- group: company
  title: ''
  type: Blog
  url: https://www.surefirecyber.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.surefirecyber.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.surefirecyber.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.surefirecyber.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.surefirecyber.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/surefirecyber
- group: agent
  href: https://artifacts.apis.io/surefire-cyber/llms/surefire-cyber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surefire-cyber-llms.txt
- group: commercial
  href: https://artifacts.apis.io/surefire-cyber/terms/surefire-cyber-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/surefire-cyber-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/surefire-cyber/privacy/surefire-cyber-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/surefire-cyber-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/surefire-cyber/eligibility/surefire-cyber-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/surefire-cyber-eligibility.yml
coverage:
  checked: '2026-08-29'
  detail: 'Surefire Cyber is a services firm whose AI-enabled response platform is delivered to insurance carriers and clients as an engagement, not as a developer product: the entire web presence is a WordPress marketing site with no developer nav, no api./developer./docs. subdomain resolving at all, no GitHub organization, and no SDK under the name in any public package registry.'
  evidence:
  - status: 200
    url: https://www.surefirecyber.com/
  - status: 200
    url: https://www.surefirecyber.com/sitemap.xml
  - status: 404
    url: https://www.surefirecyber.com/openapi.json
  - status: 404
    url: https://www.surefirecyber.com/.well-known/api-catalog
  - status: 404
    url: https://www.surefirecyber.com/.well-known/agent-card.json
  - status: 404
    url: https://www.surefirecyber.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/surefirecyber
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: 'Surefire Cyber is a cyber incident response firm serving the cyber insurance ecosystem — carriers, brokers, breach-counsel law firms, and the organizations they cover. It delivers end-to-end, insurance-driven incident response: 24/7 intake and immediate containment, digital forensics and investigation, in-house threat-actor communication and ransom negotiation, data mining and restoration, cyber intelligence, and claims-ready reporting. Alongside response it sells incident response retainers with pre-negotiated rates and terms, IR plans and tabletop exercises, and a resiliency support program. The company launched in 2022 with $10M in funding led by Forgepoint Capital and is headquartered in Maryland. In February 2026 it announced a next-generation, AI-enabled response platform intended to unify the response lifecycle from intake through invoice across every stakeholder. That platform is an internal and customer-facing delivery system; Surefire Cyber publishes no public developer
  program, API reference, or machine-readable contract.'
image: https://www.surefirecyber.com/wp-content/uploads/2024/04/SFC_logo.svg
layout: provider
modified: '2026-08-29'
name: Surefire Cyber
nav: Providers
network: true
overview: 'Surefire Cyber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Incident Response, Digital Forensics, and Cyber Insurance.


  Surefire Cyber''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/surefire-cyber/surefire-cyber-2026-09-02T161311.png
security:
- kind: domain-security
  name: Surefire Cyber Domain Security
  slug: surefire-cyber-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: surefire-cyber
tags:
- Company
- Cybersecurity
- Incident Response
- Digital Forensics
- Cyber Insurance
- Ransomware
- Threat Intelligence
- Security Services
website: https://www.surefirecyber.com/
---
