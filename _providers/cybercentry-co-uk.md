---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 11.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cybercentry-co-uk/mcp/cybercentry-co-uk-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/cybercentry-co-uk-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cybercentry-co-uk/llms/cybercentry-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybercentry-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/cybercentry-co-uk/hosts/cybercentry-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cybercentry-co-uk-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cybercentry.co.uk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cybercentry.co.uk/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cybercentry
- group: auth
  href: https://artifacts.apis.io/cybercentry-co-uk/security/cybercentry-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybercentry-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cybercentry.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.cybercentry.co.uk/blog
- group: operate
  title: ''
  type: Support
  url: https://www.cybercentry.co.uk/contact-us
- group: commercial
  href: https://artifacts.apis.io/cybercentry-co-uk/terms/cybercentry-co-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cybercentry-co-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cybercentry-co-uk/privacy/cybercentry-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cybercentry-co-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cybercentry-co-uk/eligibility/cybercentry-co-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cybercentry-co-uk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cybercentry-co-uk/data-license/cybercentry-co-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cybercentry-co-uk-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cybercentry/verification-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cybercentry/erc-8126-scan-mcp
coverage:
  checked: '2026-10-30'
  detail: Public website provides human‑readable information but no machine‑readable API specification was found after probing all known hosts.
  evidence:
  - status: 200
    url: https://www.cybercentry.co.uk/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Cybercentry offers innovative, jargon‑free and affordable information security, data protection and cyber security services. The company empowers businesses to address challenges in information security, data protection and cyber security, connecting them with curated compliance, intelligence and protection services. Through its marketplace, Cybercentry provides specialist guidance, audits, threat intelligence, and advanced security tools to help organisations meet regulatory requirements, mitigate risks, and strengthen their digital defences.
image: https://cdn.website-editor.net/s/6003a981fa524de48a5e152cc9402cf8/dms3rep/multi/Cybercentry+Logo+2.png
layout: provider
modified: '2026-10-29'
name: cybercentry-co-uk
nav: Providers
network: true
overview: 'cybercentry-co-uk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Information Security, Data Protection, and Consulting.


  cybercentry-co-uk''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 15.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.59
  coverage:
    artifact_dirs: 23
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
    developer_ergonomics: 13.3
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cybercentry-co-uk/cybercentry-co-uk-2026-11-03T125942.png
security:
- kind: authentication
  name: cybercentry-co-uk Authentication
  slug: cybercentry-co-uk-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: cybercentry-co-uk Domain Security
  slug: cybercentry-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cybercentry-co-uk
tags:
- Company
- Cybersecurity
- Information Security
- Data Protection
- Consulting
- United Kingdom
website: https://www.cybercentry.co.uk/
---
