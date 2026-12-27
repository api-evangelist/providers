---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    cli: quarter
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/preveil/rate-limits/preveil-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/preveil-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.preveil.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.preveil.com/
- group: docs
  title: ''
  type: Documentation
  url: https://preveil.atlassian.net/wiki/spaces/ESD/overview
- group: operate
  title: ''
  type: Support
  url: https://www.preveil.com/support-page/
- group: operate
  title: ''
  type: HelpCenter
  url: https://servicedesk.preveil.com/servicedesk/customer/portals
- group: company
  title: ''
  type: Blog
  url: https://www.preveil.com/resources/?resource-type=blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PreVeil
- group: commercial
  title: ''
  type: Pricing
  url: https://www.preveil.com/new-pricing-page/
- group: start
  title: ''
  type: SignUp
  url: https://www.preveil.com/createaccount/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.preveil.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.preveil.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.preveil.com/vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/preveil/security/preveil-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/preveil-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/preveil/security/preveil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preveil-domain-security.yml
- group: design
  href: https://artifacts.apis.io/preveil/lifecycle/preveil-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/preveil-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.preveil.com/
- group: operate
  href: https://artifacts.apis.io/preveil/changelog/preveil-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/preveil-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/preveil/plans/preveil-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/preveil-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/preveil/cli/preveil-cli.yml
  title: ''
  type: CLI
  url: cli/preveil-cli.yml
- group: build
  href: https://artifacts.apis.io/preveil/packages/preveil-packages.yml
  title: ''
  type: Packages
  url: packages/preveil-packages.yml
- group: design
  href: https://artifacts.apis.io/preveil/conformance/preveil-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preveil-conformance.yml
- group: auth
  href: https://artifacts.apis.io/preveil/conformance/preveil-conformance.yml
  title: ''
  type: Compliance
  url: conformance/preveil-conformance.yml
- group: agent
  href: https://artifacts.apis.io/preveil/llms/preveil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preveil-llms.txt
- group: commercial
  href: https://artifacts.apis.io/preveil/terms/preveil-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/preveil-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/preveil/privacy/preveil-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/preveil-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/preveil/eligibility/preveil-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/preveil-eligibility.yml
coverage:
  checked: '2026-08-26'
  detail: PreVeil ships end-user encrypted email and file-sharing clients and publishes no developer program at all — there is no api./developer./docs. host in DNS, /openapi.json and every /.well-known/ path 404 on www.preveil.com, the web.preveil.com SPA answers 200 with an HTML shell for every path including /openapi.json and /.well-known/agent-card.json, and a full-text search of PreVeil's own Confluence knowledge base for "API" returns one hit that is an Android API-level requirement; the only documented programmatic surfaces are a bundled Drive Upload CLI that talks to a machine-local daemon and a licensed SIEM Connector appliance that exports logs as syslog.
  evidence:
  - status: 404
    url: https://www.preveil.com/openapi.json
  - status: 404
    url: https://www.preveil.com/.well-known/api-catalog
  - status: 200
    url: https://web.preveil.com/openapi.json
  - status: 404
    url: https://collections.preveil.com/openapi.json
  - status: 200
    url: https://preveil.atlassian.net/wiki/rest/api/search?cql=space=ESD%20and%20text~%22API%22
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'PreVeil is a Boston-based end-to-end encrypted email and file-sharing platform built for organizations that must protect Controlled Unclassified Information (CUI) and meet CMMC 2.0 Level 2, DFARS 252.204-7012, ITAR, NIST SP 800-171, HIPAA and GDPR obligations. Its architecture removes the central point of compromise: every message and file is encrypted on the endpoint with per-user keys the service never holds, privileged administrative actions require multi-party cryptographic consent through Approval Groups, and there are no passwords to phish. The platform ships PreVeil Drive (encrypted file sharing and sync through Windows Explorer, Mac Finder or a browser), PreVeil Email (which layers onto existing Outlook, Apple Mail and Gmail clients), PreVeil Express for free browser-based external collaboration, an Admin Console with tamper-proof activity logging, e-discovery and device management, a licensed SIEM Connector appliance that exports those logs in syslog format, and a
  Compliance Accelerator and GRC platform for CMMC documentation. PreVeil publishes no public developer API, SDK or OpenAPI definition; its documented programmatic surface is the first-party PreVeil Drive Upload command-line tool and the SIEM Connector.'
image: https://www.preveil.com/wp-content/uploads/2020/11/logo-preveil.svg
layout: provider
modified: '2026-10-06'
name: PreVeil
nav: Providers
network: true
overview: 'PreVeil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Encryption, End-to-End Encryption, Email, File Sharing, and Security.


  PreVeil''s developer surface includes documentation, support, engineering blog, pricing, signup flow, changelog, CLI, and 20 more developer resources.'
plans:
- name: PreVeil Plans Pricing
  plan_count: 5
  slug: preveil-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: PreVeil Rate Limits
  slug: preveil-rate-limits
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ferpa
    - jurisdiction: US
      standard: glba
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/preveil/preveil-2026-09-02T151953.png
security:
- kind: domain-security
  name: PreVeil Domain Security
  slug: preveil-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PreVeil Vulnerability Disclosure
  slug: preveil-vulnerability-disclosure
  summary_line: contact published
slug: preveil
tags:
- Encryption
- End-to-End Encryption
- Email
- File Sharing
- Security
- Compliance
- CMMC
- ITAR
- CUI
- Defense
- Cybersecurity
- Data Protection
website: https://www.preveil.com/
---
