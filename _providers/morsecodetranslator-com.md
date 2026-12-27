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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Morse Code Translator provides an open MCP endpoint for AI assistants to translate text to Morse code without an API key. Documentation is available at the MCP page.
  name: Morse Code Translator API
  slug: morse-code-translator-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/morsecodetranslator-com/well-known/morsecodetranslator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morsecodetranslator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/morsecodetranslator-com/hosts/morsecodetranslator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morsecodetranslator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/morsecodetranslator-com/vendors/morsecodetranslator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morsecodetranslator-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/morsecodetranslator-com/packages/morsecodetranslator-com-packages.yml
  title: ''
  type: SDKs
  url: packages/morsecodetranslator-com-packages.yml
- group: build
  href: https://artifacts.apis.io/morsecodetranslator-com/packages/morsecodetranslator-com-packages.yml
  title: ''
  type: Packages
  url: packages/morsecodetranslator-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morsecodetranslator.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://morsecodetranslator.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morsecodetranslator.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://morsecodetranslator.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morse-translator
- group: auth
  href: https://artifacts.apis.io/morsecodetranslator-com/security/morsecodetranslator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morsecodetranslator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morsecodetranslator.com
- group: docs
  title: ''
  type: Documentation
  url: https://morsecodetranslator.com/mcp/
coverage:
  checked: '2026-11-22'
  detail: Provider's documentation is a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://morsecodetranslator.com/mcp/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Morse Code Translator provides a free online tool that converts text to Morse code and vice‑versa. The service includes a practice game, an alphabet reference, and audio playback of Morse signals. It offers an open MCP (Model Context Protocol) endpoint that lets AI assistants translate text without requiring an API key, supporting up to 60 requests per minute. The site also hosts tutorials, a blog, and support resources for users learning Morse code.
image: https://morsecodetranslator.com/assets/og/index.png?v=5
layout: provider
modified: '2026-11-22'
name: Morse Code Translator
nav: Providers
network: true
overview: 'Morse Code Translator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Morse Code, Translator, Education, and Audio.


  Morse Code Translator''s developer surface includes support, documentation, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 16.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Morse Code Translator Domain Security
  slug: morsecodetranslator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: morsecodetranslator-com
tags:
- Company
- Morse Code
- Translator
- Education
- Audio
website: https://morsecodetranslator.com
---
