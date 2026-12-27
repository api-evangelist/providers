---
access_model:
  confidence: high
  label: Affiliation-gated · No public self-serve access
  onboarding: unknown
  pricing: free
  public: false
  source:
  - https://developer.hku.hk/
  - https://api.hku.hk/
  - authentication/hku-authentication.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: University of Hong Kong Agentic Access
  operation_count: 8
  slug: hku-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: The University of Hong Kong's own Shibboleth SAML 2.0 identity provider, entityID https://hkafidp.hku.hk/idp/shibboleth, scope hku.hk. It self-publishes signed metadata (HTTP 200, application/xml, 14,
  name: HKU Shibboleth Identity Provider
  slug: identity-federation
- description: HKU Information Technology Services runs an Azure API Management gateway at api.hku.hk and a developer portal at developer.hku.hk. Since 17 March 2026 the portal has issued subscription keys to studen
  name: HKU ITS API Developer Portal and Gateway
  slug: its-api-portal
- description: HKU Scholars Hub is the University's DSpace-based open-access institutional repository and current research information system, on HKU's own host. It is documented as exposing an OAI-PMH metadata inte
  name: HKU Scholars Hub OAI-PMH
  slug: scholars-hub-oai
- description: HKU DataHub is the University's research-data repository, running as a Figshare tenancy — datahub.hku.hk is a CNAME to figshare.com and the same content is served at hku.figshare.com. The data, the co
  name: HKU DataHub (Figshare tenancy)
  slug: datahub-figshare
- description: 'HKU Libraries'' discovery layer runs on Ex Libris Primo VE at julac-hku.primo.exlibrisgroup.com under the JULAC consortium view 852JULAC_HKU. The catalog records are HKU''s; the discovery and Alma APIs '
  name: HKU Libraries Discovery (Ex Libris Primo tenancy)
  slug: library-primo
- description: HKU's Microsoft Entra ID tenant (42f9b54e-2477-41ba-bf09-7a0d2a83ff09) publishes a live OpenID Connect discovery document for the hku.hk domain. It is institution-specific and machine-readable, but it
  name: HKU Microsoft Entra ID Tenant
  slug: entra-tenant
- baseURL: https://hkafidp.hku.hk/idp/shibboleth
  baseurl_source: declared
  conformant_ops: 2
  description: Metadata documents that describe the identity service.
  name: University of Hong Kong Discovery API
  slug: hku-discovery-api
- baseURL: https://hkafidp.hku.hk/idp/shibboleth
  baseurl_source: declared
  description: OAuth 2.0 / OpenID Connect protocol endpoints.
  name: University of Hong Kong O Auth API
  slug: hku-oauth-api
artifact_total: 28
collections:
- collection_type: open
  name: Figshare altmetric API
  slug: open-hku-altmetric-api
- collection_type: open
  name: Figshare altmetric articles API
  slug: open-hku-articles-api
- collection_type: open
  name: Figshare altmetric authors API
  slug: open-hku-authors-api
- collection_type: open
  name: Figshare altmetric collections API
  slug: open-hku-collections-api
- collection_type: open
  name: Figshare altmetric institutions API
  slug: open-hku-institutions-api
- collection_type: open
  name: Figshare altmetric oauth API
  slug: open-hku-oauth-api
- collection_type: open
  name: Figshare altmetric other API
  slug: open-hku-other-api
- collection_type: open
  name: Figshare altmetric profiles API
  slug: open-hku-profiles-api
- collection_type: open
  name: Figshare altmetric projects API
  slug: open-hku-projects-api
- collection_type: open
  name: Figshare altmetric symplectic API
  slug: open-hku-symplectic-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.hku.hk/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hku.hk/
- group: other
  title: ''
  type: IdentityFederation
  url: https://hkafidp.hku.hk/idp/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://hub.hku.hk/
- group: other
  title: ''
  type: OpenData
  url: https://datahub.hku.hk/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://julac-hku.primo.exlibrisgroup.com/discovery/search?vid=852JULAC_HKU:HKU
- group: other
  title: ''
  type: ResearchComputing
  url: https://hpc.hku.hk/
- group: other
  title: ''
  type: AIPolicy
  url: https://aied.talic.hku.hk/aipolicy/
- group: build
  title: ''
  type: AITooling
  url: https://genai.hku.hk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hku.hk/about/policies_reports/privacy_policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.hku.hk/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.hku.hk/press/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hku.hk/press/rss.xml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/hku-official
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/university-of-hong-kong/
- group: docs
  href: https://artifacts.apis.io/hku/openapi/_original/hku-identity-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/hku-identity-openapi.yml
- group: agent
  href: https://artifacts.apis.io/hku/well-known/hku-adfs-openid-configuration.json
  title: ''
  type: WellKnown
  url: well-known/hku-adfs-openid-configuration.json
- group: docs
  href: https://artifacts.apis.io/hku/json-schema/hku-openid-configuration.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hku-openid-configuration.schema.json
- group: build
  href: https://artifacts.apis.io/hku/examples/hku-identity-examples.yml
  title: ''
  type: Examples
  url: examples/hku-identity-examples.yml
- group: auth
  href: https://artifacts.apis.io/hku/authentication/hku-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hku-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hku/scopes/hku-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hku-scopes.yml
- group: design
  href: https://artifacts.apis.io/hku/errors/hku-errors.yml
  title: ''
  type: ErrorCatalog
  url: errors/hku-errors.yml
- group: design
  href: https://artifacts.apis.io/hku/conformance/hku-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hku-conformance.yml
- group: design
  href: https://artifacts.apis.io/hku/vocabulary/hku-identity-attributes.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hku-identity-attributes.yml
- group: design
  href: https://artifacts.apis.io/hku/json-ld/hku-organization.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hku-organization.jsonld
- group: design
  href: https://artifacts.apis.io/hku/rules/hku-identity-rules.yml
  title: ''
  type: SpectralRules
  url: rules/hku-identity-rules.yml
- group: design
  href: https://artifacts.apis.io/hku/lifecycle/hku-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hku-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/hku/security/hku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hku-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hku/plans/hku-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hku-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hku/rate-limits/hku-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hku-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hku/finops/hku-finops.yml
  title: ''
  type: FinOps
  url: finops/hku-finops.yml
- group: other
  href: https://artifacts.apis.io/hku/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  href: https://artifacts.apis.io/hku/ai-preferences/hku-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hku-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hku/data-license/hku-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hku-data-license.yml
- group: other
  href: https://artifacts.apis.io/hku/privacy/hku-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hku-privacy-policy.yml
coverage:
  detail: 'HKU operates real APIs and a real gateway, but the only route to their contracts is an institutional sign-in. developer.hku.hk returns 200 on every route and redirects all of them to /signin; api.hku.hk answers with the Azure API Management 404 envelope on every unauthenticated path. What is publicly readable is identity infrastructure — a Shibboleth SAML IdP and an AD FS OIDC issuer, both on HKU hosts, both machine-readable, both catalogued here. Two further surfaces are blocked rather than absent: hub.hku.hk (DSpace/OAI-PMH) sits behind a Cloudflare challenge, and datahub.hku.hk (Figshare tenancy) returns an empty 202 to machine clients. No fabrication was needed to fill the gap and none was performed.'
  evidence:
  - status: 200
    url: https://hkafidp.hku.hk/idp/shibboleth
  - status: 200
    url: https://adfs.hku.hk/adfs/.well-known/openid-configuration
  - status: 200
    url: https://adfs.hku.hk/adfs/discovery/keys
  - status: 200
    url: https://adfs.hku.hk/FederationMetadata/2007-06/FederationMetadata.xml
  - status: 401
    url: https://adfs.hku.hk/adfs/userinfo
  - note: redirects to /signin
    status: 200
    url: https://developer.hku.hk/apis
  - status: 404
    url: https://api.hku.hk/
  - note: Cloudflare challenge
    status: 403
    url: https://hub.hku.hk/oai/request?verb=Identify
  - note: empty body
    status: 202
    url: https://datahub.hku.hk/
  - status: 404
    url: https://www.hku.hk/robots.txt
  - status: 404
    url: https://www.hku.hk/llms.txt
  - note: empty array — the official GitHub org has no public repositories
    status: 200
    url: https://api.github.com/orgs/hku-official/repos
  reason: auth-required
  state: gated
created: '2026-06-03'
description: 'The University of Hong Kong (HKU) is a public research university in Hong Kong SAR, founded in 1911 and ranked in the top 30 of the QS World University Rankings. It operates no public, self-serve API programme. The machine-readable surfaces HKU genuinely runs on its own hosts are identity infrastructure: a Shibboleth SAML 2.0 identity provider at hkafidp.hku.hk, registered with the Hong Kong Access Federation in 2016 and exported to eduGAIN with REFEDS Research and Scholarship and SIRTFI declarations, and an AD FS OAuth 2.0 / OpenID Connect issuer at adfs.hku.hk publishing a live discovery document and JWKS. HKU ITS also runs an Azure API Management gateway (api.hku.hk) and developer portal (developer.hku.hk) that opened GenAI chat-completion, embedding and image-generation APIs to students in March 2026 — but every portal route redirects to institutional sign-in, so no specification, scope or endpoint list is publicly readable. Its research repository is a Figshare tenancy
  and its library discovery is an Ex Libris Primo tenancy: real institutional facts, vendor-operated contracts, recorded here as tenant relationships rather than credited to HKU. HKU publishes no OpenAPI, no robots.txt on its main host, no llms.txt, no status page and no API changelog.'
finops:
- has_sources: true
  method: derived
  name: University of Hong Kong Finops
  primary_unit: ''
  service_category: ''
  slug: hku-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hku.png
json_schemas:
- name: HKU AD FS OpenID Provider Metadata
  property_count: 26
  slug: hku-openid-configuration.schema
jsonld:
- class_count: 0
  name: Hku Organization Context
  property_count: 0
  slug: hku-organization
layout: provider
modified: '2026-09-16'
name: University of Hong Kong
nav: Providers
network: true
overview: 'University of Hong Kong publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Discovery API, O Auth API, and 6 more. Tagged areas include Education, Higher Education, University, Hong Kong, and Identity Federation.


  The University of Hong Kong catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  University of Hong Kong''s developer surface includes support, engineering blog, GitHub presence, code examples, authentication, and 30 more developer resources.'
plans:
- name: University of Hong Kong Plans Pricing
  plan_count: 2
  slug: hku-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: University of Hong Kong Rate Limits
  slug: hku-rate-limits
rules:
- authorship: generated
  effective_rule_count: 11
  extends: []
  name: University of Hong Kong — identity rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 5
  slug: hku-identity-rules
scopes:
- name: University of Hong Kong Scopes
  scope_count: 9
  slug: hku-scopes
  summary_line: 9 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 18.4
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.75
  coverage:
    artifact_dirs: 31
    catalog_earned: 71.0
    catalog_earned_first_party: 25.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 40.9
    contract_quality: 24.8
    developer_ergonomics: 27.9
    discoverability: 76.8
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hku/hku-2026-06-20T182806.png
security:
- kind: authentication
  name: University of Hong Kong Authentication
  slug: hku-authentication
  summary_line: oauth2/openIdConnect/saml2/apiKey · 4 schemes
- kind: domain-security
  name: University of Hong Kong Domain Security
  slug: hku-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hku
tags:
- Education
- Higher Education
- University
- Hong Kong
- Identity Federation
- SSO
- Research Data
- Open Access
- Artificial Intelligence
- Research Computing
website: https://www.hku.hk/
---
