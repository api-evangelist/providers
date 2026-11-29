---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 47
  human_in_the_loop: 0
  name: Arcadia Agentic Access
  operation_count: 102
  slug: arcadia-power-agentic-access
  summary_line: 102 operations · 47 acting
api_count: 1
apis:
- description: Arcadia Connect is a hosted credential-collection web experience that handles utility account onboarding — credential capture, MFA flows, one-time passcodes, and credential refresh — without requiring
  name: Arcadia Connect API
  slug: arcadia-connect-api
- description: Arcadia Signal provides utility tariff and energy rate data and calculations for use in cost-benefit analyses, bill audits, project forecasting, and financial modeling. Signal powers the Tariff & Ener
  name: Arcadia Signal API
  slug: arcadia-signal-api
- description: List, retrieve, and resend webhooks for asynchronous Plug platform events including statement availability, meter activation, interval data readiness, and credential lifecycle changes. Arcadia recomme
  name: Arcadia Webhooks API
  slug: arcadia-webhooks-api
- description: 'The legacy Utility Cloud REST API — predecessor to the Plug API — still documented for existing integrations. New integrations should use the Plug API; the Utility Cloud version remains available for '
  name: Arcadia Utility Cloud API (Legacy)
  slug: arcadia-utility-cloud-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Utility accounts discovered for a credential.
  name: Arcadia Accounts API
  slug: arcadia-power-accounts-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Utility-login credentials used to pull data on behalf of customers.
  name: Arcadia Credentials API
  slug: arcadia-power-credentials-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Source documents (PDFs, etc.) for statements and other artifacts.
  name: Arcadia Files API
  slug: arcadia-power-files-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Time-series consumption data, typically 15-minute resolution.
  name: Arcadia Intervals API
  slug: arcadia-power-intervals-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Individual measurement devices associated with accounts and sites.
  name: Arcadia Meters API
  slug: arcadia-power-meters-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Utility providers supported by the platform.
  name: Arcadia Providers API
  slug: arcadia-power-providers-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Physical service locations grouping meters and accounts.
  name: Arcadia Sites API
  slug: arcadia-power-sites-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Utility bills / statements pulled from the provider.
  name: Arcadia Statements API
  slug: arcadia-power-statements-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: Asynchronous events for statement, meter, and credential lifecycle.
  name: Arcadia Webhooks API
  slug: arcadia-power-webhooks-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The API Keys API from Arcadia — 3 operation(s) for api keys.
  name: Arcadia API Keys API
  slug: arcadia-power-api-keys-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Authentication API from Arcadia — 1 operation(s) for authentication.
  name: Arcadia Authentication API
  slug: arcadia-power-authentication-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Business Units API from Arcadia — 4 operation(s) for business units.
  name: Arcadia Business Units API
  slug: arcadia-power-business-units-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Custom Data API from Arcadia — 2 operation(s) for custom data.
  name: Arcadia Custom Data API
  slug: arcadia-power-custom-data-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Deletion API from Arcadia — 6 operation(s) for deletion.
  name: Arcadia Deletion API
  slug: arcadia-power-deletion-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Discovered Statements API from Arcadia — 5 operation(s) for discovered statements.
  name: Arcadia Discovered Statements API
  slug: arcadia-power-discovered-statements-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Downloads API from Arcadia — 3 operation(s) for downloads.
  name: Arcadia Downloads API
  slug: arcadia-power-downloads-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Expected Accounts API from Arcadia — 1 operation(s) for expected accounts.
  name: Arcadia Expected Accounts API
  slug: arcadia-power-expected-accounts-api
- baseURL: https://api.arcadia.com/plug
  baseurl_source: declared
  description: The Sandbox Statements API from Arcadia — 1 operation(s) for sandbox statements.
  name: Arcadia Sandbox Statements API
  slug: arcadia-power-sandbox-statements-api
artifact_total: 75
collections:
- collection_type: postman
  name: Arcadia Plug Accounts API
  slug: postman-arcadia-power-accounts-api
- collection_type: postman
  name: Arcadia Plug Accounts Credentials API
  slug: postman-arcadia-power-credentials-api
- collection_type: postman
  name: Arcadia Plug Accounts Files API
  slug: postman-arcadia-power-files-api
- collection_type: postman
  name: Arcadia Plug Accounts Intervals API
  slug: postman-arcadia-power-intervals-api
- collection_type: postman
  name: Arcadia Plug Accounts Meters API
  slug: postman-arcadia-power-meters-api
- collection_type: postman
  name: Arcadia Plug Accounts OAuth API
  slug: postman-arcadia-power-oauth-api
- collection_type: postman
  name: Arcadia Plug Accounts Organizations API
  slug: postman-arcadia-power-organizations-api
- collection_type: postman
  name: Arcadia Plug Accounts Providers API
  slug: postman-arcadia-power-providers-api
- collection_type: postman
  name: Arcadia Plug Accounts Sites API
  slug: postman-arcadia-power-sites-api
- collection_type: postman
  name: Arcadia Plug Accounts Statements API
  slug: postman-arcadia-power-statements-api
- collection_type: postman
  name: Arcadia Plug Accounts Webhooks API
  slug: postman-arcadia-power-webhooks-api
- collection_type: open
  name: Arcadia Plug API
  slug: open-arcadia-plug-api
- collection_type: open
  name: Arcadia Plug Accounts API
  slug: open-arcadia-power-accounts-api
- collection_type: open
  name: Arcadia Plug Accounts Credentials API
  slug: open-arcadia-power-credentials-api
- collection_type: open
  name: Arcadia Plug Accounts Files API
  slug: open-arcadia-power-files-api
- collection_type: open
  name: Arcadia Plug Accounts Intervals API
  slug: open-arcadia-power-intervals-api
- collection_type: open
  name: Arcadia Plug Accounts Meters API
  slug: open-arcadia-power-meters-api
- collection_type: open
  name: Arcadia Plug Accounts OAuth API
  slug: open-arcadia-power-oauth-api
- collection_type: open
  name: Arcadia Plug Accounts Organizations API
  slug: open-arcadia-power-organizations-api
- collection_type: open
  name: Arcadia Plug Accounts Providers API
  slug: open-arcadia-power-providers-api
- collection_type: open
  name: Arcadia Plug Accounts Sites API
  slug: open-arcadia-power-sites-api
- collection_type: open
  name: Arcadia Plug Accounts Statements API
  slug: open-arcadia-power-statements-api
- collection_type: open
  name: Arcadia Plug Accounts Webhooks API
  slug: open-arcadia-power-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/arcadia-power/capabilities/arcadia-power-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/arcadia-power-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.arcadia.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/arcadia/overview
- group: agent
  href: https://artifacts.apis.io/arcadia-power/agentic-access/arcadia-power-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arcadia-power-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arcadia-power/security/arcadia-power-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arcadia-power-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arcadia-power/security/arcadia-power-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arcadia-power-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arcadia-power/security/arcadia-power-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcadia-power-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arcadia-power/authentication/arcadia-power-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arcadia-power-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.arcadia.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.arcadia.com/arc
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arcadia.com/docs/api-quick-start-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/docs/arcadia-data-model
- group: start
  title: ''
  type: Signup
  url: https://dashboard.arcadia.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arcadiapower
- group: company
  title: ''
  type: Blog
  url: https://www.arcadia.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.arcadia.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arcadia.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arcadia.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arcadiapower
- group: company
  title: ''
  type: Press
  url: https://www.arcadia.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/v2022-12-21-Signal/docs/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/docs/connect-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcadia.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/arcadia-power/plans/arcadia-power-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arcadia-power-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arcadia-power/rate-limits/arcadia-power-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arcadia-power-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arcadia-power/finops/arcadia-power-finops.yml
  title: ''
  type: FinOps
  url: finops/arcadia-power-finops.yml
- group: other
  href: https://artifacts.apis.io/arcadia-power/compliance/arcadia-power-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arcadia-power-compliance.yml
created: '2026-05-25T00:00:00.000Z'
description: Arcadia is a clean-energy access and energy-intelligence company that operates Arc, a utility data platform giving developers programmatic access to utility bills, statements, meters, interval (15-minute) usage data, tariff rates, and provider metadata across thousands of US and international utilities. Arc combines the Plug API for utility data, Arcadia Connect for hosted credential collection and MFA, Signal for tariff and rate calculations, and webhooks for asynchronous events. Arcadia powers solar and storage modeling, EV charging, energy management, property management, and carbon accounting for customers including Ford, EVgo, Enphase, Oracle, UPS, Conagra, Penske, and ~25% of the Fortune 500. In April 2026 Arcadia acquired ENGIE Impact, adding utility bill management, energy procurement advisory, and sustainability reporting capabilities.
features:
- Arc — unified utility data platform for bills, meters, intervals, providers, and sites
- Plug API for programmatic access to statements, meters, interval data, accounts, sites, providers, and files
- Arcadia Connect hosted credential UI handles utility logins, MFA, and one-time passcodes without partners storing utility credentials
- Signal API for tariff calculations, energy rates, and rate-based cost-benefit analysis
- 15-minute interval data for electric meters with bulk and on-demand delivery
- Coverage across thousands of US utilities plus international expansion
- OAuth 2.0 client-credentials authentication with one-hour bearer tokens
- Arcadia-Version request header for date-pinned API versioning (default 2024-02-21)
- Sandbox mode for safe end-to-end testing of credentials, statements, and intervals
- Webhook events for statement availability, meter activation, interval readiness, credential MFA, and lifecycle changes
- CSV download requests and bulk export streaming for large statement and interval pulls
- Arcadia Data Model normalizes provider tariffs, charges, taxes, and usage into a unified shape
- Enterprise Utility Bill Management, Energy Procurement Advisory, and Sustainability Reporting solutions
- ENGIE Impact acquired (April 2026) — sustainability advising, utility bill management, and procurement consultancy now under Arcadia
- Trusted by Ford, EVgo, Enphase, Oracle, UPS, Conagra, Penske, Iron Mountain, Intuit, and 25% of the Fortune 500
- Manages nearly $100B in utility spend and 580 million MWh of annual electricity usage post-ENGIE Impact
- Built for solar & storage, EV charging, energy management, property management, and carbon accounting integrators
finops:
- has_sources: true
  method: generated
  name: Arcadia Finops
  primary_unit: ''
  service_category: ''
  slug: arcadia-power-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arcadia-power.png
json_schemas:
- name: Arcadia Interval Series
  property_count: 7
  slug: arcadia-interval
- name: Arcadia Meter
  property_count: 15
  slug: arcadia-meter
- name: Arcadia Statement
  property_count: 19
  slug: arcadia-statement
jsonld:
- class_count: 30
  name: Arcadia Power Context
  property_count: 8
  slug: arcadia-power-context
layout: provider
modified: '2026-05-25'
name: Arcadia
nav: Providers
network: true
overview: 'Arcadia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Accounts API, Credentials API, Files API, and 19 more. Tagged areas include Energy, Clean Energy, Utility Data, Climate, and Sustainability.


  The Arcadia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arcadia''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, engineering blog, changelog, and 23 more developer resources.'
plans:
- name: Arcadia Plans Pricing
  plan_count: 4
  slug: arcadia-power-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Arcadia Rate Limits
  slug: arcadia-power-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Arcadia — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: arcadia-power-jsonschema-spectral-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.47
      facet: regulatory
      mean: 13.2
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 9.8
    contract_quality: 69.1
    developer_ergonomics: 46.4
    discoverability: 58.9
    operational_transparency: 35.7
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 60.0
      total: 30
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arcadia-power/arcadia-power-2026-06-20T172402.png
security:
- kind: authentication
  name: Arcadia Authentication
  slug: arcadia-power-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Arcadia Domain Security
  slug: arcadia-power-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arcadia Vulnerability Disclosure
  slug: arcadia-power-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Arcadia Trust Center
  slug: arcadia-power-trust-center
  summary_line: SOC 2, ISO 27001
slug: arcadia-power
tags:
- Energy
- Clean Energy
- Utility Data
- Climate
- Sustainability
- Carbon Accounting
- Solar
- Storage
- EV Charging
- Decarbonization
- Energy Intelligence
- Utilities
website: https://www.arcadia.com/
---
