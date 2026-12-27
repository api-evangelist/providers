---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Ruby Programming Language and Popular API Gems Agentic Access
  operation_count: 22
  slug: ruby-agentic-access
  summary_line: 22 operations · 8 acting
api_count: 1
apis:
- description: 'The HTTP client class shipped with the Ruby standard library. Provides class and instance methods for GET, POST, PUT, DELETE, HEAD, PATCH, OPTIONS, TRACE plus WebDAV methods (COPY, LOCK, MKCOL, MOVE, '
  name: Net::HTTP (Ruby Standard Library)
  slug: net-http
- description: Version 2 of the rubygems.org registry API. Adds gem version detail endpoints with optional platform query parameter, returning richer metadata than v1.
  name: RubyGems.org Registry API v2
  slug: rubygems-registry-api-v2
- description: Dependency manager for Ruby. Reads a Gemfile, resolves and installs gems from rubygems.org or alternate sources, and writes Gemfile.lock for reproducible installs across environments. Ships as part of
  name: Bundler
  slug: bundler
- description: A language for describing the structure of Ruby programs. Lets developers declare classes, modules, method signatures, instance variables and inheritance in separate .rbs files so type checkers and ID
  name: RBS (Ruby Type Signatures)
  slug: rbs
- description: Simple but flexible HTTP client library with a common interface over many adapters (Net::HTTP, Typhoeus, Patron, Excon, HTTPClient, and others) and Rack-style middleware for request/response processin
  name: Faraday
  slug: faraday
- description: HTTP client gem that "makes consuming RESTful web services dead easy" via a class-level DSL. Wraps Net::HTTP with parsing, query handling, and authentication helpers.
  name: HTTParty
  slug: httparty
- description: Fast Ruby HTTP client built on the llhttp parser with a chainable request-building API, streaming bodies, persistent connections, and fine-grained timeout control.
  name: http.rb
  slug: http-rb
- description: EXtended HTTP(S) CONnections library focused on performance, persistent connections, and predictable behavior. Used as an adapter under Faraday and inside Fog/cloud SDKs.
  name: Excon
  slug: excon
- description: Libcurl-based HTTP client built for running HTTP requests in parallel. Pairs well with Hydra for fan-out integrations against many APIs at once.
  name: Typhoeus
  slug: typhoeus
- description: Simple HTTP and REST client for Ruby inspired by Sinatra's microframework style. Provides class-level GET/POST/PUT/DELETE helpers.
  name: REST Client
  slug: rest-client
- description: Long-standing Ruby HTTP client providing "the functionality of libwww-perl (LWP) in Ruby". Supports keep-alive, cookies, proxies, and SSL.
  name: HTTPClient
  slug: httpclient
- description: Rails generated with the --api flag boots a slimmer middleware stack and an ApplicationController inheriting from ActionController::API (rather than ActionController::Base), making Rails a first-class
  name: Ruby on Rails (API Mode)
  slug: rails-api
- description: '"DSL for quickly creating web applications in Ruby with minimal effort." Widely used to stand up small HTTP APIs and microservices without the ceremony of a full-stack framework.'
  name: Sinatra
  slug: sinatra
- description: '"Opinionated framework for creating REST-like APIs in Ruby." Provides a routing DSL with parameter validation, versioning, and content-negotiation helpers; runs standalone or mounted in Rails.'
  name: Grape
  slug: grape
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Activity API from Ruby Programming Language and Popular API Gems — 2 operation(s) for activity.
  name: Ruby Programming Language and Popular API Gems Activity API
  slug: ruby-activity-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: The API Keys API from Ruby Programming Language and Popular API Gems — 1 operation(s) for api keys.
  name: Ruby Programming Language and Popular API Gems API Keys API
  slug: ruby-api-keys-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Downloads API from Ruby Programming Language and Popular API Gems — 2 operation(s) for downloads.
  name: Ruby Programming Language and Popular API Gems Downloads API
  slug: ruby-downloads-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: The Gems API from Ruby Programming Language and Popular API Gems — 4 operation(s) for gems.
  name: Ruby Programming Language and Popular API Gems API
  slug: ruby-gems-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: The OIDC API from Ruby Programming Language and Popular API Gems — 1 operation(s) for oidc.
  name: Ruby Programming Language and Popular API Gems OIDC API
  slug: ruby-oidc-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: The Owners API from Ruby Programming Language and Popular API Gems — 1 operation(s) for owners.
  name: Ruby Programming Language and Popular API Gems Owners API
  slug: ruby-owners-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Profiles API from Ruby Programming Language and Popular API Gems — 1 operation(s) for profiles.
  name: Ruby Programming Language and Popular API Gems Profiles API
  slug: ruby-profiles-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: The Versions API from Ruby Programming Language and Popular API Gems — 3 operation(s) for versions.
  name: Ruby Programming Language and Popular API Gems Versions API
  slug: ruby-versions-api
- baseURL: https://rubygems.org/api/v1
  baseurl_source: declared
  description: The Webhooks API from Ruby Programming Language and Popular API Gems — 4 operation(s) for webhooks.
  name: Ruby Programming Language and Popular API Gems Webhooks API
  slug: ruby-webhooks-api
artifact_total: 69
collections:
- collection_type: open
  name: RubyGems.org Registry Activity API
  slug: open-ruby-activity-api
- collection_type: open
  name: RubyGems.org Registry Activity API Keys API
  slug: open-ruby-api-keys-api
- collection_type: open
  name: RubyGems.org Registry Activity Downloads API
  slug: open-ruby-downloads-api
- collection_type: open
  name: RubyGems.org Registry Activity Gems API
  slug: open-ruby-gems-api
- collection_type: open
  name: RubyGems.org Registry Activity OIDC API
  slug: open-ruby-oidc-api
- collection_type: open
  name: RubyGems.org Registry Activity Owners API
  slug: open-ruby-owners-api
- collection_type: open
  name: RubyGems.org Registry Activity Profiles API
  slug: open-ruby-profiles-api
- collection_type: open
  name: RubyGems.org Registry Activity Versions API
  slug: open-ruby-versions-api
- collection_type: open
  name: RubyGems.org Registry Activity Webhooks API
  slug: open-ruby-webhooks-api
- collection_type: open
  name: RubyGems.org Registry API
  slug: open-rubygems-registry
common:
- group: other
  href: https://artifacts.apis.io/ruby/capabilities/ruby-capability-edges.yml
  title: Ruby Programming Language and Popular API Gems Business Capability Map
  type: CapabilityMap
  url: capabilities/ruby-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ruby/ruby/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ruby/ruby/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ruby/ruby/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/ruby/agentic-access/ruby-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ruby-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ruby/security/ruby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruby-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ruby/authentication/ruby-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ruby-authentication.yml
- group: design
  href: https://artifacts.apis.io/ruby/rules/rubygems-registry-rules.yml
  title: ''
  type: SpectralRules
  url: rules/rubygems-registry-rules.yml
- group: design
  href: https://artifacts.apis.io/ruby/vocabulary/ruby-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ruby-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ruby/json-ld/ruby-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ruby-context.jsonld
- group: company
  title: ''
  type: Website
  url: https://www.ruby-lang.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ruby-lang.org/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ruby-lang.org/en/documentation/quickstart/
- group: other
  title: ''
  type: Downloads
  url: https://www.ruby-lang.org/en/downloads/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.ruby-lang.org/en/news/
- group: auth
  title: ''
  type: Security
  url: https://www.ruby-lang.org/en/security/
- group: operate
  title: ''
  type: Community
  url: https://www.ruby-lang.org/en/community/
- group: company
  title: ''
  type: Blog
  url: https://www.ruby-lang.org/en/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ruby
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rubygems
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rails
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ruby/ruby
- group: start
  title: ''
  type: Registry
  url: https://rubygems.org/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rubygems.org/
- group: company
  title: ''
  type: Blog
  url: https://blog.rubygems.org/
- group: commercial
  title: ''
  type: License
  url: https://www.ruby-lang.org/en/about/license.txt
- group: commercial
  href: https://artifacts.apis.io/ruby/terms/ruby-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ruby-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ruby/data-license/ruby-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ruby-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ruby/blade-mcp
created: '2026-05-23'
description: 'A profile of the Ruby programming language ecosystem from an API perspective: the language and its standard library HTTP surface (Net::HTTP), the rubygems.org package registry and its public v1/v2 REST API, Bundler, RBS type signatures, popular HTTP/REST client gems (Faraday, http.rb, HTTParty, Excon, Typhoeus, REST Client, HTTPClient), and the major Ruby frameworks used to build APIs (Rails API mode, Sinatra, Grape).'
examples:
- key_count: 2
  name: Rubygems Registry Create Webhook Example
  slug: rubygems-registry-create-webhook-example
- key_count: 20
  name: Rubygems Registry Get Gem Example
  slug: rubygems-registry-get-gem-example
features:
- description: Ruby is a dynamic, open-source programming language with a focus on simplicity and productivity, with everything-is-an-object semantics.
  name: Dynamic, Object-Oriented Language
- description: Net::HTTP ships in the standard library and covers GET/POST/PUT/ DELETE/HEAD/PATCH/OPTIONS/TRACE plus WebDAV verbs and TLS.
  name: Standard Library HTTP Client
- description: rubygems.org exposes versioned v1 and v2 REST APIs over HTTPS for discovering, publishing, and managing gems with JSON or YAML responses.
  name: Public Package Registry API
- description: /api/v1/oidc/ endpoints let CI providers exchange OIDC tokens for short-lived RubyGems API keys instead of long-lived secrets.
  name: Trusted Publishing via OIDC
- description: RBS provides a separate-file type signature language so Ruby code can carry an explicit, machine-checkable contract for IDEs and type checkers.
  name: Type Signatures with RBS
- description: rails new --api generates a Rails app with a JSON-oriented middleware stack and ActionController::API as the base class.
  name: API-First Rails
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ruby.png
integrations:
- description: The default gem source for bundler and the gem CLI, accessible over HTTPS at https://rubygems.org and https://rubygems.org/api/v1.
  name: rubygems.org Registry
- description: ruby/setup-ruby installs prebuilt Ruby versions in CI for building, testing, and publishing gems.
  name: GitHub Actions (setup-ruby)
- description: /api/v1/oidc/ exchanges short-lived CI OIDC tokens for scoped rubygems.org API keys, eliminating long-lived secrets.
  name: OIDC Trusted Publishing
- description: rubygems.org serves gem downloads and the API surface through Fastly edge caching, tracked on status.rubygems.org.
  name: Fastly CDN
- description: Ruby core security issues are reported through the official HackerOne program and the security@ruby-lang.org mailing list.
  name: HackerOne Vulnerability Disclosure
json_schemas:
- name: DownloadCount
  property_count: 2
  slug: ruby-download-count
- name: Profile
  property_count: 3
  slug: ruby-profile
- name: TotalDownloads
  property_count: 1
  slug: ruby-total-downloads
- name: Gem
  property_count: 20
  slug: rubygems-registry-gem
- name: Owner
  property_count: 3
  slug: rubygems-registry-owner
- name: Version
  property_count: 13
  slug: rubygems-registry-version
- name: WebHook
  property_count: 2
  slug: rubygems-registry-webhook
json_structures:
- name: Rubygems Registry Gem Structure
  property_count: 19
  slug: rubygems-registry-gem-structure
- name: Rubygems Registry Version Structure
  property_count: 13
  slug: rubygems-registry-version-structure
jsonld:
- class_count: 20
  name: Ruby Context
  property_count: 17
  slug: ruby-context
layout: provider
modified: '2026-09-16'
name: Ruby Programming Language and Popular API Gems
nav: Providers
network: true
overview: 'Ruby Programming Language and Popular API Gems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Activity API, API Keys API, Downloads API, and 20 more. Tagged areas include Programming Language, Ruby, HTTP, REST, and API Client.


  The Ruby Programming Language and Popular API Gems catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ruby Programming Language and Popular API Gems'' developer surface includes authentication, documentation, getting-started guide, release notes, engineering blog, and 24 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ruby Programming Language and Popular API Gems — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ruby-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Ruby Programming Language and Popular API Gems — rubygems registry rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 2
  slug: rubygems-registry-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 18.4
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 74.1
    developer_ergonomics: 59.8
    discoverability: 64.3
    operational_transparency: 47.6
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ruby/ruby-2026-06-20T193244.png
security:
- kind: authentication
  name: Ruby Programming Language and Popular API Gems Authentication
  slug: ruby-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ruby Programming Language and Popular API Gems Domain Security
  slug: ruby-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ruby
solutions:
- description: A caching proxy and private gem server for organizations that need air-gapped or controlled gem distribution.
  name: Self-Hosted RubyGems with Gemstash
- description: Production JSON API backends built on Rails --api mode with Active Record, Active Job, and Action Cable as needed.
  name: Rails-Powered API Backends
- description: Lightweight HTTP services and API gateways built on Sinatra's minimal DSL.
  name: Sinatra Microservices
tags:
- Programming Language
- Ruby
- HTTP
- REST
- API Client
- Framework
- Library
- Package Registry
use_cases:
- description: Calling external REST APIs from Ruby scripts, jobs, and services using Net::HTTP, Faraday, http.rb, HTTParty, or Excon.
  name: Consuming Third-Party HTTP APIs
- description: Standing up REST/JSON APIs with Rails in --api mode, Sinatra, or Grape, optionally documented with OpenAPI tooling.
  name: Building JSON APIs
- description: Releasing libraries to rubygems.org via the v1 publish endpoints and the gem and bundler CLIs, including trusted-publishing flows.
  name: Publishing and Managing Gems
- description: Running gemstash as a rubygems.org cache and private gem server inside an enterprise.
  name: Mirroring or Caching a Private Gem Server
- description: Writing .rbs signatures so type checkers and IDEs can validate method shapes against the implementation.
  name: Static Analysis and IDE Support
website: https://www.ruby-lang.org/
---
