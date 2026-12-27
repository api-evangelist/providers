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
- group: agent
  href: https://artifacts.apis.io/pdfhaul-com/llms/pdfhaul-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdfhaul-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pdfhaul-com/well-known/pdfhaul-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdfhaul-com-security.txt
- group: auth
  href: https://artifacts.apis.io/pdfhaul-com/well-known/pdfhaul-com-pdfhaul-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pdfhaul-com-pdfhaul-security.txt
- group: agent
  href: https://artifacts.apis.io/pdfhaul-com/well-known/pdfhaul-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdfhaul-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdfhaul-com/hosts/pdfhaul-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdfhaul-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdfhaul-com/vendors/pdfhaul-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdfhaul-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pdfhaul.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.pdfhaul.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pdfhaul.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://www.pdfhaul.com/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pdfhaul.com/developer
- group: company
  title: ''
  type: Blog
  url: https://www.pdfhaul.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.pdfhaul.com/
- group: auth
  href: https://artifacts.apis.io/pdfhaul-com/security/pdfhaul-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pdfhaul-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pdfhaul-com/security/pdfhaul-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdfhaul-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pdfhaul.com/
coverage:
  checked: '2026-11-20'
  detail: The provider's website is a JavaScript‑rendered single‑page app with no machine‑readable API specification discovered.
  evidence:
  - status: 200
    url: https://www.pdfhaul.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PDFHaul provides free online PDF processing tools, offering over 20 utilities such as merging, splitting, compressing, converting, and editing PDFs without requiring an account. The service is accessible via a web interface and mobile apps for iOS and Android, emphasizing privacy with a policy of deleting user files after processing.
image: https://www.pdfhaul.com/og-image.jpg
layout: provider
modified: '2026-11-20'
name: PDFHaul
nav: Providers
network: true
overview: 'PDFHaul is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Tools, Free, Online, and Privacy.


  PDFHaul''s developer surface includes engineering blog, documentation, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.89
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
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PDFHaul Domain Security
  slug: pdfhaul-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PDFHaul Vulnerability Disclosure
  slug: pdfhaul-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pdfhaul-com
tags:
- PDF
- Tools
- Free
- Online
- Privacy
website: https://www.pdfhaul.com/
---
